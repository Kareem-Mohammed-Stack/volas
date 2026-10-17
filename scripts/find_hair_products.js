const fs = require('fs');
const path = require('path');

const data = JSON.parse(fs.readFileSync(path.join(__dirname, 'store_audit_data.json'), 'utf8'));

data.products.forEach(p => {
  if (p.images && p.images[0] && p.images[0].url) {
    if (p.title.toLowerCase().includes('hair') || p.title.toLowerCase().includes('straight') || p.title.toLowerCase().includes('curler') || p.title.toLowerCase().includes('iron') || p.title.toLowerCase().includes('dryer') || p.title.toLowerCase().includes('comb')) {
      console.log(`Product: "${p.title}" (${p.handle}) -> Img: ${p.images[0].url}`);
    }
  }
});
