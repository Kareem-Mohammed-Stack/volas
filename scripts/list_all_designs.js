const fs = require('fs');
const data = JSON.parse(fs.readFileSync('./scripts/store_audit_data.json', 'utf8'));

let count = 0;
data.products.forEach(p => {
  p.images.forEach((img, idx) => {
    count++;
    if (img.url.includes('Designs_')) {
      console.log(`${p.handle} [${idx}]: ${img.url}`);
    }
  });
});
console.log('Total images scanned:', count);
