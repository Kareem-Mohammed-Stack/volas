const fs = require('fs');

let items = [];
if (fs.existsSync('./inventory.json')) {
  const inv = JSON.parse(fs.readFileSync('./inventory.json', 'utf8'));
  const prods = Array.isArray(inv) ? inv : (inv.products || []);
  prods.forEach(p => {
    (p.images || []).forEach(img => {
      const src = img.src || img.url || '';
      items.push({ handle: p.handle, title: p.title, src });
    });
  });
}

console.log('Total images found in inventory:', items.length);
const podiumImgs = items.filter(x => x.src.includes('Designs_'));
console.log('Designs_ images in inventory:', podiumImgs.length);
podiumImgs.forEach(x => console.log(x.handle + ' -> ' + x.src));
