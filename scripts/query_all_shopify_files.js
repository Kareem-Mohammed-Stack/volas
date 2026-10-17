const { runGraphQL } = require('./cli_graphql.js');

try {
  const data = runGraphQL(`
    query {
      files(first: 250) {
        nodes {
          ... on MediaImage {
            id
            image {
              url
            }
          }
          ... on GenericFile {
            id
            url
          }
        }
        pageInfo {
          hasNextPage
          endCursor
        }
      }
    }
  `);

  const nodes = data?.files?.nodes || [];
  console.log('Total files nodes:', nodes.length);
  nodes.forEach(n => {
    const u = n.image?.url || n.url;
    if (u) console.log(u);
  });
} catch(e) {
  console.error(e);
}
