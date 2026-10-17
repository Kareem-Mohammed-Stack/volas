const fs = require('fs');
const data = JSON.parse(fs.readFileSync('./scripts/store_audit_data.json', 'utf8'));

const colMap = {};

data.products.forEach(p => {
  p.collections.forEach(col => {
    const key = typeof col === 'object' ? (col.handle || col.title) : col;
    if (!colMap[key]) colMap[key] = [];
    colMap[key].push({
      title: p.title,
      handle: p.handle,
      img: p.images[0]?.url
    });
  });
});

Object.keys(colMap).forEach(key => {
  console.log(`\n=== Collection: "${key}" (${colMap[key].length} products) ===`);
  colMap[key].forEach((p, idx) => {
    console.log(`  ${idx+1}. ${p.title} (${p.handle}) -> Image: ${p.img}`);
  });
});
