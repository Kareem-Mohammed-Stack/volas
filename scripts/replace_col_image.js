const { runGraphQL } = require('./cli_graphql.js');

// Step 1: Remove existing image
const removeMutation = `
  mutation removeImg {
    collectionUpdate(input: {
      id: "gid://shopify/Collection/723238027613"
      image: null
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

console.log('Removing image...');
const res1 = runGraphQL(removeMutation);
console.log(JSON.stringify(res1, null, 2));

// Step 2: Set new image
const setMutation = `
  mutation setImg {
    collectionUpdate(input: {
      id: "gid://shopify/Collection/723238027613"
      image: {
        src: "https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0045_Vostara_Professional_Hair_Dryer_with_Negative_Ion_Technology.jpg?v=1788431878"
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

console.log('Setting new image...');
const res2 = runGraphQL(setMutation);
console.log(JSON.stringify(res2, null, 2));
