const fs = require('fs');
const path = require('path');

const data = JSON.parse(fs.readFileSync(path.join(__dirname, 'store_audit_data.json'), 'utf8'));

// Collections:
// 1. Electronics (gid://shopify/Collection/723238027613)
// 2. Cosmetics (gid://shopify/Collection/723237470557)
// 3. Pets (gid://shopify/Collection/723238453597)
// 4. accessories (gid://shopify/Collection/723237339485)
// 5. Best sellers (gid://shopify/Collection/723237273949)
// 6. New Arrivals (gid://shopify/Collection/717365936477)
// 7. All Products (gid://shopify/Collection/698364428637)

const collectionIds = {
  'Electronics': 'gid://shopify/Collection/723238027613',
  'Cosmetics': 'gid://shopify/Collection/723237470557',
  'Pets': 'gid://shopify/Collection/723238453597',
  'accessories': 'gid://shopify/Collection/723237339485',
  'Best sellers': 'gid://shopify/Collection/723237273949',
  'New Arrivals': 'gid://shopify/Collection/717365936477',
  'All Products': 'gid://shopify/Collection/698364428637'
};

const results = [];

data.products.forEach((p, idx) => {
  const current = p.collections.map(c => c.title);
  const cleanDesc = (p.descriptionHtml || '').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
  
  results.push({
    index: idx + 1,
    id: p.id,
    title: p.title,
    handle: p.handle,
    status: p.status,
    productType: p.productType,
    currentCollections: current,
    desc: cleanDesc
  });
});

fs.writeFileSync(path.join(__dirname, 'full_review_dataset.json'), JSON.stringify(results, null, 2), 'utf8');
console.log('Saved full_review_dataset.json');
