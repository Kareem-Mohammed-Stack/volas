const fs = require('fs');
const path = require('path');

const data = JSON.parse(fs.readFileSync(path.join(__dirname, 'store_audit_data.json'), 'utf8'));

data.products.forEach((p, idx) => {
  const img = p.images[0]?.url || 'No Image';
  console.log(`${idx+1}. [${p.handle}] ${p.title} -> ${img}`);
});
