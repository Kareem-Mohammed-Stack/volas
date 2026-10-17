const fs = require('fs');
const path = require('path');

const data = JSON.parse(fs.readFileSync(path.join(__dirname, 'store_audit_data.json'), 'utf8'));

const colMap = {};
data.products.forEach(p => {
  p.collections.forEach(colTitleOrHandle => {
    if (!colMap[colTitleOrHandle]) colMap[colTitleOrHandle] = [];
    colMap[colTitleOrHandle].push({
      id: p.id,
      title: p.title,
      handle: p.handle,
      img: p.images[0]?.url
    });
  });
});

Object.keys(colMap).forEach(handle => {
  console.log(`\n=== ${handle} (Total: ${colMap[handle].length}) ===`);
  colMap[handle].forEach((p, idx) => {
    console.log(`  ${idx+1}. ${p.title} (${p.handle}) -> Image: ${p.img}`);
  });
});
