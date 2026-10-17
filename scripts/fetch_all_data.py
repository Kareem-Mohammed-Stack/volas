import sys
import json
import os
import subprocess
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')

STORE = "11agbq-wz.myshopify.com"
SHOPIFY_CMD = r"C:\Users\zezos\AppData\Roaming\npm\shopify.cmd"
ENV = os.environ.copy()
ENV["npm_config_loglevel"] = "silent"

def run_graphql(query: str, variables: dict = None) -> dict:
    query_file = Path("temp_query.graphql")
    query_file.write_bytes(query.encode("utf-8"))
    
    cmd = [
        SHOPIFY_CMD, "store", "execute",
        "--store", STORE,
        "--json",
        "--query-file", str(query_file)
    ]
    
    var_file = None
    if variables is not None:
        var_file = Path("temp_vars.json")
        var_file.write_text(json.dumps(variables), encoding="utf-8")
        cmd.extend(["--variable-file", str(var_file)])
        
    proc = subprocess.run(cmd, env=ENV, capture_output=True)
    stdout = proc.stdout.decode("utf-8", errors="replace")
    stderr = proc.stderr.decode("utf-8", errors="replace")
    
    if query_file.exists():
        query_file.unlink()
    if var_file and var_file.exists():
        var_file.unlink()
        
    if proc.returncode != 0:
        print(f"Error running shopify CLI: {stderr}\nSTDOUT: {stdout}")
        return None
        
    try:
        start_idx = stdout.find('{')
        if start_idx != -1:
            parsed = json.loads(stdout[start_idx:])
            if "data" in parsed:
                return parsed
            return {"data": parsed}
        return None
    except Exception as e:
        print(f"Failed to decode JSON: {e}")
        return None

def fetch_all_products():
    query = """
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
            description
            featuredImage {
              url
              altText
            }
            images(first: 10) {
              edges {
                node {
                  url
                  altText
                }
              }
            }
            tags
            vendor
            productType
            variants(first: 10) {
              edges {
                node {
                  id
                  title
                  price
                }
              }
            }
          }
        }
      }
    }
    """
    all_products = []
    cursor = None
    while True:
        data = run_graphql(query, {"cursor": cursor} if cursor else {})
        if not data or 'data' not in data:
            break
        conn = data['data']['products']
        for edge in conn['edges']:
            all_products.append(edge['node'])
        print(f"Fetched {len(all_products)} products so far...")
        if not conn['pageInfo']['hasNextPage']:
            break
        cursor = conn['pageInfo']['endCursor']
    return all_products

def fetch_all_articles():
    query = """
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
            blog {
              id
              handle
              title
            }
            image {
              url
              altText
            }
            isPublished
            publishedAt
            tags
            body
          }
        }
      }
    }
    """
    all_articles = []
    cursor = None
    while True:
        data = run_graphql(query, {"cursor": cursor} if cursor else {})
        if not data or 'data' not in data:
            break
        conn = data['data']['articles']
        for edge in conn['edges']:
            all_articles.append(edge['node'])
        print(f"Fetched {len(all_articles)} articles so far...")
        if not conn['pageInfo']['hasNextPage']:
            break
        cursor = conn['pageInfo']['endCursor']
    return all_articles

if __name__ == "__main__":
    print("Fetching all products from Shopify...")
    products = fetch_all_products()
    print(f"Total products fetched: {len(products)}")
    Path("scripts/all_store_products.json").write_text(json.dumps(products, indent=2, ensure_ascii=False), encoding="utf-8")

    print("\nFetching all articles from Shopify...")
    articles = fetch_all_articles()
    print(f"Total articles fetched: {len(articles)}")
    Path("scripts/all_store_articles.json").write_text(json.dumps(articles, indent=2, ensure_ascii=False), encoding="utf-8")
    print("All data fetched and saved successfully.")
