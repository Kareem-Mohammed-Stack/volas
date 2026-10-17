import { execSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = dirname(fileURLToPath(import.meta.url));
const outPath = join(__dirname, 'pet-comb-option-update-out.json');
const cmd = `shopify store execute --store 11agbq-wz.myshopify.com --allow-mutations --query-file "${join(__dirname, 'product-option-update.graphql')}" --variable-file "${join(__dirname, 'pet-comb-option-update-vars.json')}" --json --output-file "${outPath}"`;
execSync(cmd, { stdio: 'inherit' });
console.log(readFileSync(outPath, 'utf8'));
