const { runGraphQL } = require('./cli_graphql.js');

try {
  const res = runGraphQL(`
    query {
      __type(name: "Mutation") {
        fields(includeDeprecated: true) {
          name
        }
      }
    }
  `);
  console.log('Menu mutations:', res.__type.fields.filter(f => f.name.toLowerCase().includes('menu')));
} catch (e) {
  console.error('Error:', e);
}
