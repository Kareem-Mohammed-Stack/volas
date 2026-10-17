const { runGraphQL } = require('./cli_graphql.js');

const mutation = `
  mutation testColUpdate {
    collectionUpdate(input: {
      id: "gid://shopify/Collection/723237339485"
      image: {
        src: "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0010_Gemini_Generated_Image_r8rnl6r8rnl6r8rn.jpg?v=1788431670"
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
  const res = runGraphQL(mutation);
  console.log(JSON.stringify(res, null, 2));
} catch (e) {
  console.error('Error:', e);
}
