const { runGraphQL } = require('./cli_graphql.js');

const res = runGraphQL(`
  query {
    collections(first: 20) {
      edges {
        node {
          id
          title
          handle
          ruleSet {
            appliedDisjunctively
            rules {
              column
              relation
              condition
            }
          }
        }
      }
    }
  }
`);
console.log(JSON.stringify(res, null, 2));
