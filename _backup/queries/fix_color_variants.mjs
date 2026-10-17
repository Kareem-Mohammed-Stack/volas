import { execSync } from 'node:child_process';
import { readFileSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = dirname(fileURLToPath(import.meta.url));
const audit = JSON.parse(readFileSync(join(__dirname, 'color-audit-result.json'), 'utf8'));
const COLOR_NAMES = new Set(['color', 'colour', 'shade']);

const MUTATION = join(__dirname, 'test-variant-media.graphql');
const outPath = join(__dirname, 'fix-color-result.json');

function norm(s) {
  return s.toLowerCase().replace(/[^a-z0-9]/g, '');
}

function titleCaseColor(s) {
  return s
    .trim()
    .split(/\s+/)
    .map((w) => w.charAt(0).toUpperCase() + w.slice(1).toLowerCase())
    .join(' ');
}

function pickMediaForColor(colorValue, mediaNodes, used) {
  const n = norm(colorValue);
  for (const m of mediaNodes) {
    if (used.has(m.id)) continue;
    const url = m.preview?.image?.url || '';
    if (norm(url).includes(n)) return m.id;
  }
  for (const m of mediaNodes) {
    if (!used.has(m.id)) return m.id;
  }
  return null;
}

function runMutation(productId, variantMedia) {
  if (!variantMedia.length) return { skipped: true };
  const varsPath = join(__dirname, 'fix-color-vars-temp.json');
  writeFileSync(varsPath, JSON.stringify({ productId, variantMedia }));
  const resultPath = join(__dirname, 'fix-color-page-temp.json');
  const cmd = `shopify store execute --store 11agbq-wz.myshopify.com --query-file "${MUTATION}" --variable-file "${varsPath}" --allow-mutations --json --output-file "${resultPath}"`;
  execSync(cmd, { stdio: 'inherit' });
  return JSON.parse(readFileSync(resultPath, 'utf8'));
}

const results = [];

for (const p of audit.products) {
  const colorOpt = (p.options || []).find((o) => COLOR_NAMES.has(o.name.toLowerCase()));
  if (!colorOpt) continue;

  const mediaNodes = (p.media?.nodes || []).filter((m) => m.mediaContentType === 'IMAGE');
  if (!mediaNodes.length) {
    results.push({ handle: p.handle, status: 'no_media' });
    continue;
  }

  const used = new Set();
  const variantMedia = [];

  for (const colorValue of colorOpt.values) {
    const mediaId = pickMediaForColor(colorValue, mediaNodes, used);
    if (!mediaId) continue;
    used.add(mediaId);

    const variants = p.variants.nodes.filter((v) =>
      v.selectedOptions.some((so) => COLOR_NAMES.has(so.name.toLowerCase()) && so.value === colorValue)
    );

    for (const v of variants) {
      if (v.image) continue;
      variantMedia.push({ variantId: v.id, mediaIds: [mediaId] });
    }
  }

  if (!variantMedia.length) {
    results.push({ handle: p.handle, status: 'already_linked' });
    continue;
  }

  try {
    const res = runMutation(p.id, variantMedia);
    const errors = res.productVariantAppendMedia?.userErrors || [];
    results.push({
      handle: p.handle,
      status: errors.length ? 'error' : 'updated',
      linked: variantMedia.length,
      errors,
    });
  } catch (e) {
    results.push({ handle: p.handle, status: 'failed', message: String(e.message || e) });
  }
}

writeFileSync(outPath, JSON.stringify(results, null, 2));
console.log('Done', results.filter((r) => r.status === 'updated').length, 'products updated');
