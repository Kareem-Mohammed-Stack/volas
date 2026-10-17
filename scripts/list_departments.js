const fs = require('fs');
const path = require('path');

const products = JSON.parse(fs.readFileSync(path.join(__dirname, 'verified_live_products.json'), 'utf8'));

// Department lists
console.log('=== NUTRITIONS (8 products) ===');
products.filter(p => p.collections.includes('Cosmetics')).forEach((p, i) => {
  console.log(`${i+1}. ${p.title} (${p.handle})`);
});

console.log('\n=== PETS (8 products) ===');
products.filter(p => p.collections.includes('Pets')).forEach((p, i) => {
  console.log(`${i+1}. ${p.title} (${p.handle})`);
});

console.log('\n=== ELECTRONICS (35 products currently) ===');
products.filter(p => p.collections.includes('Electronics')).forEach((p, i) => {
  console.log(`${i+1}. ${p.title} (${p.handle})`);
});

console.log('\n=== ACCESSORIES (38 products currently) ===');
products.filter(p => p.collections.includes('accessories')).forEach((p, i) => {
  console.log(`${i+1}. ${p.title} (${p.handle})`);
});
