const { runGraphQL } = require('./cli_graphql.js');

const collectionsToUpdate = [
  {
    name: 'Electronics',
    id: 'gid://shopify/Collection/723238027613',
    src: 'https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0070_Vostara_Portable_USB_Rechargeable_Bladeless_Mini_Fan.jpg?v=1788446993'
  },
  {
    name: 'Accessories',
    id: 'gid://shopify/Collection/723237339485',
    src: 'https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0010_Gemini_Generated_Image_r8rnl6r8rnl6r8rn.jpg?v=1788431670'
  },
  {
    name: 'Cosmetics',
    id: 'gid://shopify/Collection/723237470557',
    src: 'https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0067_Vostara_Best_Nature_s_Cosmetics_Organic_Soursop_Oil.jpg?v=1788438932'
  },
  {
    name: 'Pets',
    id: 'gid://shopify/Collection/723238453597',
    src: 'https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0042_Vostara_Round_Fluffy_Plush_Pet_Bed.jpg?v=1788432185'
  },
  {
    name: 'Best sellers',
    id: 'gid://shopify/Collection/723237273949',
    src: 'https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0026_Vostora_Adjustable_Heating_Massage_Neck_Pillow_with_Memory_Foam.jpg?v=1788433487'
  },
  {
    name: 'New arrivals',
    id: 'gid://shopify/Collection/717365936477',
    src: 'https://cdn.shopify.com/s/files/1/1029/9064/3549/files/Designs_0000_Gemini_Generated_Image_r1zx3lr1zx3lr1zx.jpg?v=1788438754'
  }
];

async function updateAll() {
  for (const item of collectionsToUpdate) {
    console.log(`Setting featured image for ${item.name} (${item.id})...`);
    const mutation = `
      mutation setColImg($id: ID!, $src: String!) {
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
    const res = runGraphQL(mutation, { id: item.id, src: item.src });
    console.log(`Result:`, JSON.stringify(res));
  }
  console.log('\nAll 6 collection images updated successfully.');
}

updateAll().catch(e => {
  console.error('Error:', e);
  process.exit(1);
});
