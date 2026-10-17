const fs = require('fs');
const https = require('https');
const path = require('path');

// Load environment variables from .env if present
const envPath = path.join(__dirname, '.env');
if (fs.existsSync(envPath)) {
  const envContent = fs.readFileSync(envPath, 'utf8');
  envContent.split('\n').forEach(line => {
    const match = line.match(/^\s*([\w.-]+)\s*=\s*(.*)?\s*$/);
    if (match) {
      let val = match[2] || '';
      val = val.replace(/^['"](.*)['"]$/, '$1'); // remove quotes
      process.env[match[1]] = val;
    }
  });
}

const token = process.env.SHOPIFY_API_TOKEN;
if (!token) {
  console.error("Error: SHOPIFY_API_TOKEN environment variable not set. Please set it or add it to .env file.");
  process.exit(1);
}

const shopDomain = '11agbq-wz.myshopify.com';
const apiVersion = '2024-01';

async function shopifyGraphQL(query, variables = {}) {
  return new Promise((resolve, reject) => {
    const data = JSON.stringify({ query, variables });

    const options = {
      hostname: shopDomain,
      path: `/admin/api/${apiVersion}/graphql.json`,
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'X-Shopify-Access-Token': token,
        'Content-Length': Buffer.byteLength(data)
      }
    };

    const req = https.request(options, (res) => {
      let body = '';
      res.on('data', (chunk) => body += chunk);
      res.on('end', () => {
        if (res.statusCode >= 200 && res.statusCode < 300) {
          try {
            const parsed = JSON.parse(body);
            if (parsed.errors) {
              reject(new Error(JSON.stringify(parsed.errors)));
            } else {
              resolve(parsed.data);
            }
          } catch (e) {
            reject(new Error(`Failed to parse JSON: ${body}`));
          }
        } else {
          reject(new Error(`HTTP ${res.statusCode}: ${body}`));
        }
      });
    });

    req.on('error', (e) => reject(e));
    req.write(data);
    req.end();
  });
}

async function fetchAllArticles() {
  let allArticles = [];
  let hasNextPage = true;
  let cursor = null;

  while (hasNextPage) {
    const query = `
      query getArticles($cursor: String) {
        articles(first: 50, after: $cursor) {
          pageInfo {
            hasNextPage
            endCursor
          }
          edges {
            node {
              id
              title
              handle
              bodyHtml
              publishedAt
              image {
                url
              }
              blog {
                id
                title
                handle
              }
            }
          }
        }
      }
    `;

    const data = await shopifyGraphQL(query, { cursor });
    const connection = data.articles;
    
    connection.edges.forEach(edge => allArticles.push(edge.node));
    
    hasNextPage = connection.pageInfo.hasNextPage;
    cursor = connection.pageInfo.endCursor;
  }
  return allArticles;
}

async function fetchAllProducts() {
  let allProducts = [];
  let hasNextPage = true;
  let cursor = null;

  while (hasNextPage) {
    const query = `
      query getProducts($cursor: String) {
        products(first: 50, after: $cursor) {
          pageInfo {
            hasNextPage
            endCursor
          }
          edges {
            node {
              id
              title
              handle
              descriptionHtml
            }
          }
        }
      }
    `;

    const data = await shopifyGraphQL(query, { cursor });
    const connection = data.products;
    
    connection.edges.forEach(edge => allProducts.push(edge.node));
    
    hasNextPage = connection.pageInfo.hasNextPage;
    cursor = connection.pageInfo.endCursor;
  }
  return allProducts;
}

async function main() {
  try {
    console.log("Fetching articles...");
    const articles = await fetchAllArticles();
    console.log(`Found ${articles.length} articles.`);

    console.log("Fetching products...");
    const products = await fetchAllProducts();
    console.log(`Found ${products.length} products.`);

    const inventory = {
      articles,
      products
    };

    fs.writeFileSync('inventory.json', JSON.stringify(inventory, null, 2));
    console.log("Successfully saved inventory to inventory.json");
  } catch (error) {
    console.error("Failed to fetch inventory:", error.message);
  }
}

main();
