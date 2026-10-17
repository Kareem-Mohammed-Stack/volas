const { runGraphQL } = require('./cli_graphql.js');

const mutation = `
  mutation testAdd {
    collectionAddProducts(
      id: "gid://shopify/Collection/723238027613"
      productIds: ["gid://shopify/Product/16492631949661"]
    ) {
      collection {
        id
        title
        productsCount {
          count
        }
      }
      userErrors {
        field
        message
      }
    }
  }
`;

try {
  const res = runGraphQL(mutation);
  console.log('Result:', JSON.stringify(res, null, 2));
} catch (e) {
  console.error('Error:', e);
}
