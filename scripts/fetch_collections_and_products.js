const { spawnSync } = require('child_process');
const fs = require('fs');
const path = require('path');

const STORE = '11agbq-wz.myshopify.com';
const SHOPIFY_CMD = process.platform === 'win32' 
  ? 'C:\\Users\\zezos\\AppData\\Roaming\\npm\\shopify.cmd'
  : 'shopify';

function runGraphQL(query, variables = null) {
  const queryFile = path.join(__dirname, 'temp_query.graphql');
  fs.writeFileSync(queryFile, query, 'utf8');

  const args = ['store', 'execute', '--store', STORE, '--json', '--query-file', queryFile];
  let varFile = null;
  if (variables) {
    varFile = path.join(__dirname, 'temp_vars.json');
    fs.writeFileSync(varFile, JSON.stringify(variables), 'utf8');
    args.push('--variable-file', varFile);
  }

  const res = spawnSync(SHOPIFY_CMD, args, { encoding: 'utf8', shell: true, maxBuffer: 50 * 1024 * 1024 });

  if (fs.existsSync(queryFile)) fs.unlinkSync(queryFile);
  if (varFile && fs.existsSync(varFile)) fs.unlinkSync(varFile);

  if (res.error) {
    throw res.error;
  }
  const stdout = res.stdout || '';
  const firstBrace = stdout.indexOf('{');
  if (firstBrace === -1) {
    throw new Error(`Invalid output: ${stdout}\nStderr: ${res.stderr}`);
  }
  const jsonStr = stdout.slice(firstBrace);
  const parsed = JSON.parse(jsonStr);
  if (parsed.errors) {
    throw new Error(JSON.stringify(parsed.errors));
  }
  return parsed.data ? parsed.data : parsed;
}

function fetchAllCollections() {
  let collections = [];
  let hasNext = true;
  let cursor = null;

  while (hasNext) {
    const query = `
      query getCollections($cursor: String) {
        collections(first: 50, after: $cursor) {
          pageInfo {
            hasNextPage
            endCursor
          }
          edges {
            node {
              id
              title
              handle
              description
              ruleSet {
                appliedDisjunctively
                rules {
                  column
                  relation
                  condition
                }
              }
              productsCount {
                count
              }
            }
          }
        }
      }
    `;
    const data = runGraphQL(query, cursor ? { cursor } : null);
    const conn = data.collections;
    for (const edge of conn.edges) {
      collections.push(edge.node);
    }
    hasNext = conn.pageInfo.hasNextPage;
    cursor = conn.pageInfo.endCursor;
    console.log(`Fetched ${collections.length} collections so far...`);
  }
  return collections;
}

function fetchAllProducts() {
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
              vendor
              tags
              descriptionHtml
              images(first: 5) {
                edges {
                  node {
                    url
                    altText
                  }
                }
              }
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
        vendor: p.vendor,
        tags: p.tags,
        descriptionHtml: p.descriptionHtml,
        images: p.images.edges.map(e => ({ url: e.node.url, alt: e.node.altText })),
        collections: p.collections.edges.map(e => ({ id: e.node.id, title: e.node.title, handle: e.node.handle }))
      });
    }
    hasNext = conn.pageInfo.hasNextPage;
    cursor = conn.pageInfo.endCursor;
    console.log(`Fetched ${products.length} products so far...`);
  }
  return products;
}

async function main() {
  console.log('Fetching all collections...');
  const collections = fetchAllCollections();
  console.log(`Total collections: ${collections.length}`);

  console.log('Fetching all products...');
  const products = fetchAllProducts();
  console.log(`Total products: ${products.length}`);

  const output = {
    collections,
    products
  };

  const outFile = path.join(__dirname, 'store_audit_data.json');
  fs.writeFileSync(outFile, JSON.stringify(output, null, 2), 'utf8');
  console.log(`Saved audit data to ${outFile}`);
}

main().catch(err => {
  console.error('Error:', err);
  process.exit(1);
});
