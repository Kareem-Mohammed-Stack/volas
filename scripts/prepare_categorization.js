const fs = require('fs');
const path = require('path');

const data = JSON.parse(fs.readFileSync(path.join(__dirname, 'store_audit_data.json'), 'utf8'));

const analysis = data.products.map((p, i) => {
  const desc = (p.descriptionHtml || '').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
  return {
    index: i + 1,
    id: p.id,
    title: p.title,
    handle: p.handle,
    status: p.status,
    productType: p.productType,
    currentCollections: p.collections.map(c => c.title),
    firstImage: p.images[0]?.url || '',
    descSnippet: desc.slice(0, 300)
  };
});

fs.writeFileSync(path.join(__dirname, 'products_categorization_workspace.json'), JSON.stringify(analysis, null, 2), 'utf8');
console.log('Saved 85 products to products_categorization_workspace.json');
