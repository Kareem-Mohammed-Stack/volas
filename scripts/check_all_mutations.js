const { runGraphQL } = require('./cli_graphql.js');

const query = `
  query {
    __type(name: "Mutation") {
      fields(includeDeprecated: true) {
        name
      }
    }
  }
`;

const res = runGraphQL(query);
const names = res.__type.fields.map(f => f.name);
console.log('Mutations with "product":', names.filter(n => n.toLowerCase().includes('product')).slice(0, 30));
console.log('Mutations with "collection":', names.filter(n => n.toLowerCase().includes('collection')));
console.log('Mutations with "collect":', names.filter(n => n.toLowerCase().includes('collect')));
