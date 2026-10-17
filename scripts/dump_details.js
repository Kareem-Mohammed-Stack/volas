const fs = require('fs');
const path = require('path');

const data = JSON.parse(fs.readFileSync(path.join(__dirname, 'store_audit_data.json'), 'utf8'));

const lines = [];
lines.push(`Total Products: ${data.products.length}\n`);

data.products.forEach((p, index) => {
  lines.push(`--- Product #${index + 1} ---`);
  lines.push(`ID: ${p.id}`);
  lines.push(`Title: ${p.title}`);
  lines.push(`Handle: ${p.handle}`);
  lines.push(`Status: ${p.status}`);
  lines.push(`Type: ${p.productType || '(empty)'}`);
  lines.push(`Tags: ${p.tags ? p.tags.join(', ') : 'none'}`);
  lines.push(`Current Collections: ${p.collections.map(c => c.title).join(', ') || 'NONE'}`);
  // Short description snippet
  const desc = (p.descriptionHtml || '').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
  lines.push(`Description snippet: ${desc.slice(0, 200)}...`);
  lines.push(`Images: ${p.images.length > 0 ? p.images[0].url : 'NO IMAGE'}`);
  lines.push('');
});

fs.writeFileSync(path.join(__dirname, 'all_products_detailed.txt'), lines.join('\n'), 'utf8');
console.log('Written all_products_detailed.txt');
