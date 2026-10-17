const fs = require('fs');
const path = require('path');

const data = JSON.parse(fs.readFileSync(path.join(__dirname, 'store_audit_data.json'), 'utf8'));

data.products.forEach(p => {
  p.images.forEach((img, i) => {
    if (img.url && (img.url.includes('Designs_') || img.url.includes('Gemini_Generated'))) {
      console.log(`[${p.handle}] [img ${i}]: ${img.url}`);
    }
  });
});
