const fs = require('fs');
const path = require('path');

const products = JSON.parse(fs.readFileSync(path.join(__dirname, 'verified_live_products.json'), 'utf8'));

console.log('Total products:', products.length);

const multi = products.filter(p => p.collections.length > 1);
console.log(`Products in multiple collections: ${multi.length}`);

multi.forEach(p => {
  console.log(`\nProduct: "${p.title}" (handle: ${p.handle})`);
  console.log(`  Collections (${p.collections.length}): ${p.collections.join(', ')}`);
});
