const fs = require('fs');
const path = require('path');

const data = JSON.parse(fs.readFileSync(path.join(__dirname, 'store_audit_data.json'), 'utf8'));

data.products.forEach(p => {
  p.images.forEach(img => {
    if (img.url && img.url.includes('Designs_')) {
      console.log(`Product: "${p.title}" (${p.handle}) -> ${img.url}`);
    }
  });
});
