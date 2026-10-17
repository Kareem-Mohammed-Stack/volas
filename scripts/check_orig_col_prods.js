const fs = require('fs');
const data = JSON.parse(fs.readFileSync('./scripts/store_audit_data.json', 'utf8'));

const collections = ['electrics', 'accessories', 'cosmetics', 'pets', 'best-sellers', 'new-arrivals'];

collections.forEach(col => {
  const prods = data.products.filter(p => p.collections.includes(col));
  console.log(`\nCollection ${col}: Total ${prods.length}`);
  prods.slice(0, 5).forEach((p, idx) => {
    console.log(`  ${idx+1}. ${p.title} (${p.handle}) -> Image: ${p.images[0]?.url}`);
  });
});
