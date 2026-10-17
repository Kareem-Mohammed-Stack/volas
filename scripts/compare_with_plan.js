const fs = require('fs');
const path = require('path');

const list = JSON.parse(fs.readFileSync(path.join(__dirname, 'audit_list.json'), 'utf8'));
const csv = fs.readFileSync(path.join(__dirname, '..', '_backup', 'previous-blog-attempt-20260913-155705', 'seo-content', 'blog-content-plan.csv'), 'utf8');

const map = {};
csv.split('\n').slice(1).forEach(line => {
  const parts = line.split(',');
  if (parts.length >= 4) {
    const handle = parts[1]?.trim();
    const col = parts[3]?.trim().replace(/^"/, '').replace(/"$/, '');
    if (handle) map[handle] = col;
  }
});

const out = [];
list.forEach(p => {
  const planCol = map[p.handle] || '(not in plan)';
  out.push(`[#${p.num}] ${p.title} (${p.handle})`);
  out.push(`  Current: [${p.currentCollections.join(', ')}]`);
  out.push(`  Plan: ${planCol}`);
  out.push('');
});

fs.writeFileSync(path.join(__dirname, 'plan_comparison.txt'), out.join('\n'), 'utf8');
console.log('Saved plan_comparison.txt');
