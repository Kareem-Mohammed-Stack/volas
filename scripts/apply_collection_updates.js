const fs = require('fs');
const path = require('path');
const { runGraphQL } = require('./cli_graphql.js');

const colIdMap = {
  'Electronics': 'gid://shopify/Collection/723238027613',
  'Cosmetics': 'gid://shopify/Collection/723237470557',
  'Pets': 'gid://shopify/Collection/723238453597',
  'accessories': 'gid://shopify/Collection/723237339485',
  'Best sellers': 'gid://shopify/Collection/723237273949',
  'New Arrivals': 'gid://shopify/Collection/717365936477',
  'All Products': 'gid://shopify/Collection/698364428637'
};

const ops = JSON.parse(fs.readFileSync(path.join(__dirname, 'collection_operations.json'), 'utf8'));

async function applyUpdates() {
  console.log('=== STARTING COLLECTION UPDATES ===\n');

  // 1. Process Removals
  for (const [colName, op] of Object.entries(ops)) {
    if (op.removeProducts && op.removeProducts.length > 0) {
      const colId = colIdMap[colName];
      const pIds = op.removeProducts.map(p => p.id);
      console.log(`Removing ${pIds.length} product(s) from collection "${colName}"...`);
      op.removeProducts.forEach(p => console.log(`  - ${p.title} (${p.id})`));

      const mutation = `
        mutation removeProductsFromCollection($id: ID!, $productIds: [ID!]!) {
          collectionRemoveProducts(id: $id, productIds: $productIds) {
            userErrors {
              field
              message
            }
          }
        }
      `;
      const res = runGraphQL(mutation, { id: colId, productIds: pIds });
      const userErrors = res.collectionRemoveProducts?.userErrors || [];
      if (userErrors.length > 0) {
        console.error(`ERROR removing products from ${colName}:`, userErrors);
      } else {
        console.log(`Successfully removed from "${colName}".\n`);
      }
    }
  }

  // 2. Process Additions
  for (const [colName, op] of Object.entries(ops)) {
    if (op.addProducts && op.addProducts.length > 0) {
      const colId = colIdMap[colName];
      const pIds = op.addProducts.map(p => p.id);
      console.log(`Adding ${pIds.length} product(s) to collection "${colName}"...`);
      op.addProducts.forEach(p => console.log(`  + ${p.title} (${p.id})`));

      // Batch in chunks of 50 if needed
      const chunkSize = 50;
      for (let i = 0; i < pIds.length; i += chunkSize) {
        const chunk = pIds.slice(i, i + chunkSize);
        const mutation = `
          mutation addProductsToCollection($id: ID!, $productIds: [ID!]!) {
            collectionAddProducts(id: $id, productIds: $productIds) {
              collection {
                id
                title
              }
              userErrors {
                field
                message
              }
            }
          }
        `;
        const res = runGraphQL(mutation, { id: colId, productIds: chunk });
        const userErrors = res.collectionAddProducts?.userErrors || [];
        if (userErrors.length > 0) {
          console.error(`ERROR adding products to ${colName}:`, userErrors);
        } else {
          console.log(`Successfully added chunk of ${chunk.length} to "${colName}".`);
        }
      }
      console.log(`Finished additions for "${colName}".\n`);
    }
  }

  console.log('=== COLLECTION UPDATES COMPLETED ===');
}

applyUpdates().catch(err => {
  console.error('Fatal error during updates:', err);
  process.exit(1);
});
