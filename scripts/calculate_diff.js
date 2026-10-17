const fs = require('fs');
const path = require('path');

const data = JSON.parse(fs.readFileSync(path.join(__dirname, 'store_audit_data.json'), 'utf8'));
const plan = JSON.parse(fs.readFileSync(path.join(__dirname, 'assignment_plan.json'), 'utf8'));

// Collections:
// Electronics: gid://shopify/Collection/723238027613
// Cosmetics: gid://shopify/Collection/723237470557
// Pets: gid://shopify/Collection/723238453597
// accessories: gid://shopify/Collection/723237339485
// Best sellers: gid://shopify/Collection/723237273949
// New Arrivals: gid://shopify/Collection/717365936477
// All Products: gid://shopify/Collection/698364428637

const colIdMap = {
  'Electronics': 'gid://shopify/Collection/723238027613',
  'Cosmetics': 'gid://shopify/Collection/723237470557',
  'Pets': 'gid://shopify/Collection/723238453597',
  'accessories': 'gid://shopify/Collection/723237339485',
  'Best sellers': 'gid://shopify/Collection/723237273949',
  'New Arrivals': 'gid://shopify/Collection/717365936477',
  'All Products': 'gid://shopify/Collection/698364428637'
};

const productMap = {};
data.products.forEach(p => productMap[p.handle] = p);

const diffs = [];
let correctedCount = 0;
let unchangedCount = 0;
let clarificationCount = 0;

plan.forEach(item => {
  const p = productMap[item.handle];
  if (!p) {
    console.error('Product not found:', item.handle);
    return;
  }

  const currentCols = p.collections.map(c => c.title);
  let desiredCols = [];

  // Determine desired collections:
  // 1. Target categories
  if (Array.isArray(item.category)) {
    desiredCols.push(...item.category);
  } else if (item.category && item.category !== 'CLARIFICATION_NEEDED') {
    desiredCols.push(item.category);
  }

  // 2. Preserve promotional collections if present currently
  if (item.preservePromotional) {
    if (currentCols.includes('Best sellers') && !desiredCols.includes('Best sellers')) {
      desiredCols.push('Best sellers');
    }
    if (currentCols.includes('New Arrivals') && !desiredCols.includes('New Arrivals')) {
      desiredCols.push('New Arrivals');
    }
  }

  // 3. Remove misassigned collections if specified
  if (item.removeCollections) {
    desiredCols = desiredCols.filter(c => !item.removeCollections.includes(c));
  }

  // Check if Shipping protection (unlisted):
  if (item.category === 'CLARIFICATION_NEEDED') {
    // Keep current or leave unassigned to retail categories
    desiredCols = [];
  }

  const toAdd = desiredCols.filter(c => !currentCols.includes(c));
  const toRemove = currentCols.filter(c => !desiredCols.includes(c));

  const isChanged = toAdd.length > 0 || toRemove.length > 0;
  if (isChanged) correctedCount++;
  else unchangedCount++;

  if (item.needsClarification) clarificationCount++;

  diffs.push({
    num: item.num,
    id: p.id,
    title: p.title,
    handle: p.handle,
    status: p.status,
    currentCollections: currentCols,
    desiredCollections: desiredCols,
    toAdd,
    toRemove,
    isChanged,
    rationale: item.rationale,
    needsClarification: !!item.needsClarification,
    clarificationNote: item.clarificationNote || null
  });
});

console.log(`Total Products: ${diffs.length}`);
console.log(`Products to Correct: ${correctedCount}`);
console.log(`Products Unchanged (Already Correct): ${unchangedCount}`);
console.log(`Products Needing Clarification: ${clarificationCount}`);

fs.writeFileSync(path.join(__dirname, 'calculated_diffs.json'), JSON.stringify(diffs, null, 2), 'utf8');

// Summary of collection additions/removals
const collectionOperations = {};
Object.keys(colIdMap).forEach(col => {
  collectionOperations[col] = {
    addProducts: [],
    removeProducts: []
  };
});

diffs.forEach(d => {
  d.toAdd.forEach(c => {
    if (collectionOperations[c]) {
      collectionOperations[c].addProducts.push({ id: d.id, title: d.title });
    }
  });
  d.toRemove.forEach(c => {
    if (collectionOperations[c]) {
      collectionOperations[c].removeProducts.push({ id: d.id, title: d.title });
    }
  });
});

console.log('\n--- Operations per Collection ---');
Object.entries(collectionOperations).forEach(([cName, ops]) => {
  console.log(`${cName}: +${ops.addProducts.length} additions, -${ops.removeProducts.length} removals`);
});

fs.writeFileSync(path.join(__dirname, 'collection_operations.json'), JSON.stringify(collectionOperations, null, 2), 'utf8');
