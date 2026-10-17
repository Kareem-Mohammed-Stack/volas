const fs = require('fs');
const path = require('path');

const data = JSON.parse(fs.readFileSync(path.join(__dirname, 'store_audit_data.json'), 'utf8'));

// We want to examine each product and categorize it:
// Categories available:
// - 'Electronics' (ID: 'gid://shopify/Collection/723238027613')
// - 'Cosmetics' (ID: 'gid://shopify/Collection/723238470557' -> wait let's get exact IDs)
// - 'Pets' (ID: 'gid://shopify/Collection/723238453597')
// - 'accessories' (ID: 'gid://shopify/Collection/723237339485')
// - 'Best sellers' (ID: 'gid://shopify/Collection/723237273949')
// - 'New Arrivals' (ID: 'gid://shopify/Collection/717365936477')
// - 'All Products' (ID: 'gid://shopify/Collection/698364428637')

const colMap = {};
data.collections.forEach(c => colMap[c.title] = c.id);

console.log('Collection ID Map:', colMap);
