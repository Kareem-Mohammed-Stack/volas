const { runGraphQL } = require('./cli_graphql.js');

try {
  const res = runGraphQL(`
    mutation test {
      menuUpdate(id: "gid://shopify/Menu/123", title: "test") {
        userErrors {
          field
          message
        }
      }
    }
  `);
  console.log('Result:', JSON.stringify(res, null, 2));
} catch (e) {
  console.error('Error:', e.message);
}
