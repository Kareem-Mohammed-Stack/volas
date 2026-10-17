const fs = require('fs');
const data = JSON.parse(fs.readFileSync('./scripts/store_audit_data.json', 'utf8'));
data.products.slice(0, 14).forEach((p, idx) => {
  const img = p.images[0]?.url || 'No Image';
  console.log((idx+1) + '. [' + p.handle + '] ' + p.title + ' -> ' + img);
});
