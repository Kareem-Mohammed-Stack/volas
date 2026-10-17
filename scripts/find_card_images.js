const fs = require('fs');
const data = JSON.parse(fs.readFileSync('./scripts/store_audit_data.json', 'utf8'));

data.products.forEach(p => {
  p.images.forEach((img, i) => {
    if (img.url && (img.url.includes('Designs_') || img.url.includes('Gemini_Generated'))) {
      console.log(p.handle + ' | ' + p.title + ' | img ' + i + ' | ' + img.url);
    }
  });
});
