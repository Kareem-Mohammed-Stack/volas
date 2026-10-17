const fs = require('fs');
const data = JSON.parse(fs.readFileSync('./scripts/store_audit_data.json', 'utf8'));

const allCols = new Set();
data.products.forEach(p => {
  p.collections.forEach(c => allCols.add(c));
});
console.log('Collection names in data.products:', Array.from(allCols));

Array.from(allCols).forEach(col => {
  const prods = data.products.filter(p => p.collections.includes(col));
  console.log(`\nCollection "${col}": Total ${prods.length}`);
  prods.slice(0, 3).forEach((p, idx) => {
    console.log(`  ${idx+1}. ${p.title} (${p.handle}) -> ${p.images[0]?.url}`);
  });
});
