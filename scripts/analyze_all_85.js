const fs = require('fs');
const path = require('path');

const products = JSON.parse(fs.readFileSync(path.join(__dirname, 'products_categorization_workspace.json'), 'utf8'));

const lines = [];
lines.push(`Total Products to analyze: ${products.length}\n`);

products.forEach(p => {
  lines.push(`[#${p.index}] ${p.title}`);
  lines.push(`  ID: ${p.id}`);
  lines.push(`  Handle: ${p.handle}`);
  lines.push(`  Type: ${p.productType || '(none)'}`);
  lines.push(`  Status: ${p.status}`);
  lines.push(`  Current: ${p.currentCollections.join(', ') || 'NONE'}`);
  lines.push(`  Desc: ${p.descSnippet.slice(0, 150)}...`);
  lines.push('--------------------------------------------------');
});

fs.writeFileSync(path.join(__dirname, 'analyzed_products.txt'), lines.join('\n'), 'utf8');
console.log('Saved UTF-8 analyzed_products.txt');
