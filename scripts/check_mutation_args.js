const { runGraphQL } = require('./cli_graphql.js');

const query = `
  query {
    addProducts: __type(name: "Mutation") {
      fields(includeDeprecated: true) {
        name
        args {
          name
          type {
            name
            kind
            ofType {
              name
              kind
              ofType {
                name
                kind
              }
            }
          }
        }
      }
    }
  }
`;

const res = runGraphQL(query);
const target = res.addProducts.fields.filter(f => ['collectionAddProducts', 'collectionAddProductsV2', 'collectionRemoveProducts'].includes(f.name));
console.log(JSON.stringify(target, null, 2));
