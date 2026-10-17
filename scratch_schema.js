const fs = require('fs');
const content = fs.readFileSync('sections/main-product.liquid', 'utf8');
const pos = content.indexOf('\"type\": \"breadcrumbs\"');
console.log(content.substring(pos, pos + 1200));
