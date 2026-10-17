const fs = require('fs');
const path = require('path');

const data = JSON.parse(fs.readFileSync(path.join(__dirname, 'store_audit_data.json'), 'utf8'));

// The 4 main departmental collections:
// - Electronics
// - Cosmetics
// - Pets
// - accessories

// Merchandising collections:
// - Best sellers
// - New Arrivals
// - All Products

const audit = data.products.map((p, idx) => {
  const num = idx + 1;
  const current = p.collections.map(c => c.title);
  const cleanDesc = (p.descriptionHtml || '').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
  
  return {
    num,
    id: p.id,
    title: p.title,
    handle: p.handle,
    type: p.productType,
    status: p.status,
    currentCollections: current,
    desc: cleanDesc
  };
});

fs.writeFileSync(path.join(__dirname, 'audit_list.json'), JSON.stringify(audit, null, 2), 'utf8');
console.log('Saved audit_list.json');
