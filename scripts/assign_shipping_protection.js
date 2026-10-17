const { runGraphQL } = require('./cli_graphql.js');

const mutation = `
  mutation addShippingProtection {
    collectionAddProducts(
      id: "gid://shopify/Collection/698364428637"
      productIds: ["gid://shopify/Product/16369495310685"]
    ) {
      collection {
        id
        title
        productsCount { count }
      }
      userErrors { field message }
    }
  }
`;

const res = runGraphQL(mutation);
console.log(JSON.stringify(res, null, 2));
