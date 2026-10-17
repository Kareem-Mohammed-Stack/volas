const { runGraphQL } = require('./cli_graphql.js');

const query = `
  query {
    type: __type(name: "CollectionAddProductsPayload") {
      fields {
        name
      }
    }
  }
`;

const res = runGraphQL(query);
console.log(JSON.stringify(res, null, 2));
