const fs = require('fs');
const path = require('path');

const products = JSON.parse(fs.readFileSync(path.join(__dirname, 'verified_live_products.json'), 'utf8'));

const departmentCollections = ['Electronics', 'Pets', 'Cosmetics', 'accessories'];

const multiDept = [];
const singleDept = [];
const noDept = [];

products.forEach(p => {
  const depts = p.collections.filter(c => departmentCollections.includes(c));
  const promos = p.collections.filter(c => ['Best sellers', 'New Arrivals'].includes(c));
  const other = p.collections.filter(c => !departmentCollections.includes(c) && !['Best sellers', 'New Arrivals'].includes(c));
  
  if (depts.length > 1) {
    multiDept.push({ product: p, depts, promos, other });
  } else if (depts.length === 1) {
    singleDept.push({ product: p, depts, promos, other });
  } else {
    noDept.push({ product: p, promos, other });
  }
});

console.log(`\n=== PRODUCTS IN MULTIPLE DEPARTMENT COLLECTIONS (${multiDept.length}) ===`);
multiDept.forEach(({ product, depts, promos }) => {
  console.log(`- "${product.title}" (${product.handle})`);
  console.log(`  Departments: [${depts.join(', ')}] | Promos: [${promos.join(', ')}]`);
});

console.log(`\n=== PRODUCTS IN NO DEPARTMENT COLLECTION (${noDept.length}) ===`);
noDept.forEach(({ product, promos, other }) => {
  console.log(`- "${product.title}" (${product.handle}) | Collections: [${product.collections.join(', ')}]`);
});

console.log(`\n=== DEPARTMENT COUNTS ===`);
departmentCollections.forEach(d => {
  const count = products.filter(p => p.collections.includes(d)).length;
  console.log(`  ${d}: ${count}`);
});
console.log(`  Total across 4 departments: ${products.reduce((acc, p) => acc + p.collections.filter(c => departmentCollections.includes(c)).length, 0)}`);
