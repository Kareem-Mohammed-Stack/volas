const fs = require('fs');
const path = require('path');

const products = JSON.parse(fs.readFileSync(path.join(__dirname, 'verified_live_products.json'), 'utf8'));

console.log(`Total Products: ${products.length}`);

// Categorize each product
const audit = products.map((p, index) => {
  const cols = p.collections;
  let categoryAssessment = '';
  
  if (cols.includes('Electronics')) {
    categoryAssessment = 'Electronics';
  } else if (cols.includes('Pets')) {
    categoryAssessment = 'Pets';
  } else if (cols.includes('Cosmetics')) {
    categoryAssessment = 'Cosmetics';
  } else if (cols.includes('accessories')) {
    categoryAssessment = 'Accessories';
  } else if (cols.includes('All Products')) {
    categoryAssessment = 'All Products (Unlisted Add-on)';
  } else {
    categoryAssessment = cols.join(', ');
  }

  return {
    num: index + 1,
    id: p.id,
    title: p.title,
    handle: p.handle,
    status: p.status,
    productType: p.productType,
    collections: cols.join(', ') || 'None',
    categoryAssessment
  };
});

fs.writeFileSync(path.join(__dirname, 'final_1by1_audit.json'), JSON.stringify(audit, null, 2), 'utf8');

console.log('Sample audit:');
audit.slice(0, 10).forEach(a => console.log(`${a.num}. ${a.title} -> [${a.collections}]`));
