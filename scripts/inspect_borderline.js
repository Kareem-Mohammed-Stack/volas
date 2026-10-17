const fs = require('fs');
const path = require('path');

const data = JSON.parse(fs.readFileSync(path.join(__dirname, 'store_audit_data.json'), 'utf8'));

const inspectIndices = [4, 7, 14, 21, 27, 28, 29, 41, 44, 45, 46, 47, 48, 49, 53, 58, 65, 84, 85];
const out = [];

inspectIndices.forEach(idx => {
  const p = data.products[idx - 1];
  out.push(`=======================================================`);
  out.push(`[#${idx}] ${p.title}`);
  out.push(`Handle: ${p.handle}`);
  out.push(`Type: ${p.productType}`);
  out.push(`Status: ${p.status}`);
  out.push(`Current Collections: ${p.collections.map(c => c.title).join(', ') || 'NONE'}`);
  const cleanDesc = (p.descriptionHtml || '').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
  out.push(`Clean Desc:\n${cleanDesc}`);
  out.push(`Images: ${p.images.map(img => img.url).slice(0, 3).join(', ')}`);
});

fs.writeFileSync(path.join(__dirname, 'borderline_clean.txt'), out.join('\n'), 'utf8');
console.log('Saved borderline_clean.txt');
