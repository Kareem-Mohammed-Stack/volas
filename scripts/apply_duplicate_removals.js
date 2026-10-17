const { runGraphQL } = require('./cli_graphql.js');

const ops = [
  {
    desc: 'Remove Smart Ring from Accessories',
    collectionId: 'gid://shopify/Collection/723237339485',
    productIds: ['gid://shopify/Product/16492627263837']
  },
  {
    desc: 'Remove Pet Spray Massage Comb from Electronics',
    collectionId: 'gid://shopify/Collection/723238027613',
    productIds: ['gid://shopify/Product/16492628902237']
  },
  {
    desc: 'Remove Neakasa Pet Grooming Clipper from Electronics',
    collectionId: 'gid://shopify/Collection/723238027613',
    productIds: ['gid://shopify/Product/16492629066077']
  },
  {
    desc: 'Remove Haisstronica Solder from Electronics',
    collectionId: 'gid://shopify/Collection/723238027613',
    productIds: ['gid://shopify/Product/16492631720285']
  },
  {
    desc: 'Remove Adjustable Heating Massage Neck Pillow from Accessories',
    collectionId: 'gid://shopify/Collection/723237339485',
    productIds: ['gid://shopify/Product/16492634145117']
  }
];

async function run() {
  for (const op of ops) {
    console.log(`Executing: ${op.desc}...`);
    const mutation = `
      mutation removeProducts($id: ID!, $productIds: [ID!]!) {
        collectionRemoveProducts(id: $id, productIds: $productIds) {
          userErrors {
            field
            message
          }
        }
      }
    `;
    const res = runGraphQL(mutation, { id: op.collectionId, productIds: op.productIds });
    console.log(`Result:`, JSON.stringify(res));
  }
  console.log('\nAll removal mutations executed.');
}

run().catch(err => {
  console.error('Error during execution:', err);
  process.exit(1);
});
