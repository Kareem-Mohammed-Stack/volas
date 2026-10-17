const fs = require('fs');
const data = JSON.parse(fs.readFileSync('./scripts/store_audit_data.json', 'utf8'));

const prods = data.products.filter(p => p.collections.some(c => (c.handle || c.title || c) === 'electrics'));
console.log(`Original electrics (${prods.length} products):`);
prods.forEach((p, idx) => {
  console.log(`${idx+1}. ${p.title} (${p.handle}) -> Image: ${p.images[0]?.url}`);
});
