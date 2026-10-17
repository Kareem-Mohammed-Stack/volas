const { spawnSync } = require('child_process');
const fs = require('fs');
const path = require('path');

const STORE = '11agbq-wz.myshopify.com';
const SHOPIFY_CMD = process.platform === 'win32'
  ? 'C:\\Users\\zezos\\AppData\\Roaming\\npm\\shopify.cmd'
  : 'shopify';

function runGraphQL(query, variables = null) {
  const queryFile = path.join(__dirname, 'temp_query.graphql');
  fs.writeFileSync(queryFile, query, 'utf8');

  const args = ['store', 'execute', '--store', STORE, '--allow-mutations', '--json', '--query-file', queryFile];
  let varFile = null;
  if (variables) {
    varFile = path.join(__dirname, 'temp_vars.json');
    fs.writeFileSync(varFile, JSON.stringify(variables), 'utf8');
    args.push('--variable-file', varFile);
  }

  const res = spawnSync(SHOPIFY_CMD, args, { encoding: 'utf8', shell: true, maxBuffer: 50 * 1024 * 1024 });

  if (fs.existsSync(queryFile)) fs.unlinkSync(queryFile);
  if (varFile && fs.existsSync(varFile)) fs.unlinkSync(varFile);

  if (res.error) throw res.error;
  const stdout = res.stdout || '';
  const firstBrace = stdout.indexOf('{');
  if (firstBrace === -1) {
    throw new Error(`Invalid output: ${stdout}\nStderr: ${res.stderr}`);
  }
  const jsonStr = stdout.slice(firstBrace);
  const parsed = JSON.parse(jsonStr);
  if (parsed.error) throw new Error(JSON.stringify(parsed.error));
  if (parsed.errors) throw new Error(JSON.stringify(parsed.errors));
  return parsed.data ? parsed.data : parsed;
}

module.exports = { runGraphQL };

if (require.main === module) {
  const query = `
    query {
      menus(first: 10) {
        edges {
          node {
            title
            handle
            items {
              title
              url
              type
              items {
                title
                url
                type
              }
            }
          }
        }
      }
    }
  `;
  const data = runGraphQL(query);
  console.log(JSON.stringify(data, null, 2));
}
