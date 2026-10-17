const fs = require('fs');
const audit = JSON.parse(fs.readFileSync('./scripts/final_1by1_audit.json', 'utf8'));

console.log('| # | Product Title | Assigned Collections | Status | Product Type |');
console.log('| :---: | :--- | :--- | :---: | :--- |');
audit.forEach(a => {
  console.log(`| ${a.num} | ${a.title.replace(/\|/g, '\\|')} | ${a.collections} | ${a.status} | ${a.productType || 'N/A'} |`);
});
