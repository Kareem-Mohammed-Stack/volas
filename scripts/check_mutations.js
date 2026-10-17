const { runGraphQL } = require('./cli_graphql.js');

const query = `
  query {
    __type(name: "Mutation") {
      fields(includeDeprecated: false) {
        name
        args {
          name
          type {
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
`;

const res = runGraphQL(query);
const fields = res.__type.fields.filter(f => f.name.toLowerCase().includes('collection'));
console.log('Collection mutation fields:', fields.map(f => f.name));
