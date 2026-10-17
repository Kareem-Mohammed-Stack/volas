const fs = require('fs');
const path = require('path');

const products = JSON.parse(fs.readFileSync(path.join(__dirname, 'verified_live_products.json'), 'utf8'));

console.log('=== BEST SELLERS (16 products) ===');
products.filter(p => p.collections.includes('Best sellers')).forEach((p, i) => {
  console.log(`${i+1}. "${p.title}" -> [${p.collections.join(', ')}]`);
});

console.log('\n=== NEW ARRIVALS (9 products) ===');
products.filter(p => p.collections.includes('New Arrivals')).forEach((p, i) => {
  console.log(`${i+1}. "${p.title}" -> [${p.collections.join(', ')}]`);
});
