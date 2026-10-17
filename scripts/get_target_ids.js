const fs = require('fs');
const path = require('path');

const products = JSON.parse(fs.readFileSync(path.join(__dirname, 'verified_live_products.json'), 'utf8'));

const targets = [
  'smart-ring',
  'sollora-pet-spray-massage-comb-cat-steam-comb-hair-comb',
  'sollora-hair-washing-brush-and-shampoo-comb',
  'haisstronica-340pcs-solder',
  'vostora-adjustable-heating-massage-neck-pillow-with-memory-foam'
];

targets.forEach(handle => {
  const p = products.find(prod => prod.handle === handle);
  if (p) {
    console.log(`${handle} -> ID: ${p.id} | Title: "${p.title}" | Collections: [${p.collections.join(', ')}]`);
  } else {
    console.log(`NOT FOUND: ${handle}`);
  }
});
