const { runGraphQL } = require('./cli_graphql.js');

const colId = 'gid://shopify/Collection/723238027613';
const correctImg = 'https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0045_Vostara_Professional_Hair_Dryer_with_Negative_Ion_Technology.jpg?v=1788431878';

const mutation = `
  mutation updateElectricsImage($id: ID!, $src: String!) {
    collectionUpdate(input: {
      id: $id
      image: {
        src: $src
      }
    }) {
      collection {
        id
        title
        image {
          url
        }
      }
      userErrors {
        field
        message
      }
    }
  }
`;

try {
  const res = runGraphQL(mutation, { id: colId, src: correctImg });
  console.log('Update result:', JSON.stringify(res, null, 2));
} catch (e) {
  console.error('Error updating electrics image:', e);
}
