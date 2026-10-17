import { execSync } from 'node:child_process';
import { writeFileSync, readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { dirname, join } from 'node:path';

const __dirname = dirname(fileURLToPath(import.meta.url));
const COLOR_NAMES = new Set(['color', 'colour', 'shade']);
const queryFile = join(__dirname, 'products-color-audit.graphql');

function run(cursor) {
  const varsPath = join(__dirname, 'products-color-vars-temp.json');
  const outPath = join(__dirname, 'products-color-page-temp.json');
  writeFileSync(varsPath, JSON.stringify({ cursor }));
  const cmd = `shopify store execute --store 11agbq-wz.myshopify.com --query-file "${queryFile}" --variable-file "${varsPath}" --json --output-file "${outPath}"`;
  execSync(cmd, { encoding: 'utf8', stdio: 'inherit' });
  const raw = JSON.parse(readFileSync(outPath, 'utf8'));
  return raw.data ?? raw.result?.data ?? raw;
}

const all = [];
let cursor = null;
for (let i = 0; i < 30; i++) {
  const data = run(cursor);
  if (!data) throw new Error('GraphQL failed');
  all.push(...data.products.nodes);
  if (!data.products.pageInfo.hasNextPage) break;
  cursor = data.products.pageInfo.endCursor;
}

const issues = [];
let colorProducts = 0;
for (const p of all) {
  const colorOpt = (p.options || []).find((o) => COLOR_NAMES.has(o.name.toLowerCase()));
  if (!colorOpt) continue;
  colorProducts++;
  for (const cv of colorOpt.values) {
    const variants = p.variants.nodes.filter((v) =>
      v.selectedOptions.some((so) => COLOR_NAMES.has(so.name.toLowerCase()) && so.value === cv)
    );
    if (!variants.length) {
      issues.push({ handle: p.handle, color: cv, issue: 'no_variants_for_value' });
      continue;
    }
    if (!variants.some((v) => v.image)) {
      issues.push({ handle: p.handle, color: cv, issue: 'no_variant_image' });
    }
  }
}

const result = {
  product_count: all.length,
  color_product_count: colorProducts,
  issue_total: issues.length,
  issues,
  products: all,
};
writeFileSync(join(__dirname, 'color-audit-result.json'), JSON.stringify(result, null, 2));
console.log(`color products: ${colorProducts}, issues: ${issues.length}`);
