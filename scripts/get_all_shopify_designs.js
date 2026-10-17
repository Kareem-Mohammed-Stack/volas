const { runGraphQL } = require('./cli_graphql.js');

async function getAllFiles() {
  let hasNext = true;
  let cursor = null;
  let allDesigns = [];

  while (hasNext) {
    const cursorArg = cursor ? `, after: "${cursor}"` : '';
    const q = `
      query {
        files(first: 250${cursorArg}) {
          nodes {
            ... on MediaImage {
              id
              image {
                url
              }
            }
            ... on GenericFile {
              id
              url
            }
          }
          pageInfo {
            hasNextPage
            endCursor
          }
        }
      }
    `;

    const res = runGraphQL(q);
    const nodes = res?.files?.nodes || [];
    nodes.forEach(n => {
      const u = n.image?.url || n.url;
      if (u && (u.includes('Designs_') || u.includes('Gemini_Generated'))) {
        allDesigns.push(u);
      }
    });

    hasNext = res?.files?.pageInfo?.hasNextPage;
    cursor = res?.files?.pageInfo?.endCursor;
    console.log(`Fetched page, total designs so far: ${allDesigns.length}, hasNext: ${hasNext}`);
  }

  console.log(`\nDONE! Found ${allDesigns.length} designs in total.`);
  const fs = require('fs');
  fs.writeFileSync('./scripts/all_shopify_designs.json', JSON.stringify(allDesigns, null, 2));
}

getAllFiles().catch(console.error);
