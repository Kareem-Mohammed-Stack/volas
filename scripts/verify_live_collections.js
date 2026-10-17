const fs = require('fs');
const path = require('path');
const { runGraphQL } = require('./cli_graphql.js');

function fetchAllProductsLive() {
  let products = [];
  let hasNext = true;
  let cursor = null;

  while (hasNext) {
    const query = `
      query getProducts($cursor: String) {
        products(first: 50, after: $cursor) {
          pageInfo {
            hasNextPage
            endCursor
          }
          edges {
            node {
              id
              title
              handle
              status
              productType
              collections(first: 20) {
                edges {
                  node {
                    id
                    title
                    handle
                  }
                }
              }
            }
          }
        }
      }
    `;
    const data = runGraphQL(query, cursor ? { cursor } : null);
    const conn = data.products;
    for (const edge of conn.edges) {
      const p = edge.node;
      products.push({
        id: p.id,
        title: p.title,
        handle: p.handle,
        status: p.status,
        productType: p.productType,
        collections: p.collections.edges.map(e => e.node.title)
      });
    }
    hasNext = conn.pageInfo.hasNextPage;
    cursor = conn.pageInfo.endCursor;
  }
  return products;
}

function fetchAllCollectionsLive() {
  const query = `
    query {
      collections(first: 50) {
        edges {
          node {
            id
            title
            handle
            productsCount {
              count
            }
          }
        }
      }
    }
  `;
  const data = runGraphQL(query);
  return data.collections.edges.map(e => ({
    id: e.node.id,
    title: e.node.title,
    handle: e.node.handle,
    count: e.node.productsCount?.count
  }));
}

async function verify() {
  console.log('Fetching live collections...');
  const collections = fetchAllCollectionsLive();
  console.log('Live Collections Counts:');
  collections.forEach(c => console.log(`  - ${c.title} (${c.handle}): ${c.count} products`));

  console.log('\nFetching live products...');
  const products = fetchAllProductsLive();
  console.log(`Fetched ${products.length} live products.`);

  const unassigned = products.filter(p => p.collections.length === 0);
  console.log(`\nProducts with NO collection: ${unassigned.length}`);
  unassigned.forEach(p => console.log(`  - ${p.title} (${p.handle}, status: ${p.status})`));

  fs.writeFileSync(path.join(__dirname, 'verified_live_products.json'), JSON.stringify(products, null, 2), 'utf8');
  console.log('\nSaved verified_live_products.json successfully.');
}

verify().catch(console.error);
