const { runGraphQL } = require('./cli_graphql.js');

try {
  const res = runGraphQL(`
    query {
      __type(name: "QueryRoot") {
        fields {
          name
          args {
            name
            type {
              name
              kind
            }
          }
        }
      }
    }
  `);
  const menuFields = res.__type.fields.filter(f => f.name.toLowerCase().includes('menu'));
  console.log('Query fields for menu:', JSON.stringify(menuFields, null, 2));
} catch (e) {
  console.error('Error:', e);
}
