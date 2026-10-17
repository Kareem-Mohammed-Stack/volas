const { runGraphQL } = require('./cli_graphql.js');

const res = runGraphQL(`
  query {
    files(first: 250) {
      edges {
        node {
          ... on GenericFile {
            id
            url
          }
          ... on MediaImage {
            id
            image {
              url
            }
          }
        }
      }
    }
  }
`);

const edges = res?.data?.files?.edges || [];
console.log('Total files found:', edges.length);
edges.forEach(e => {
  const url = e.node?.image?.url || e.node?.url || '';
  if (url.includes('Designs_') || url.includes('Gemini') || url.includes('curler') || url.includes('styler') || url.includes('hair')) {
    console.log(url);
  }
});
