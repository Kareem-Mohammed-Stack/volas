import json
import os
import subprocess
from pathlib import Path

STORE = "11agbq-wz.myshopify.com"
SHOPIFY_CMD = r"C:\Users\zezos\AppData\Roaming\npm\shopify.cmd"
ENV = os.environ.copy()
# Remove standard output pollution from npm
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
        # The CLI may output extra text before the JSON; find the first { or [
        start_idx = stdout.find('{')
        if start_idx != -1:
            parsed = json.loads(stdout[start_idx:])
            # CLI wraps result in {"data": ...} or {"errors": ...}
            if "data" in parsed:
                return parsed
            # If JSON is the raw data object, wrap it
            return {"data": parsed}
        return None
    except Exception as e:
        print(f"Failed to decode JSON: {e}")
        print(f"Raw output (first 500 chars): {stdout[:500]}")
        return None

def fetch_articles():
    all_articles = []
    has_next = True
    cursor = None
    
    while has_next:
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
                blog { handle }
                image { url altText }
                isPublished
                publishedAt
                metafields(first: 10) {
                  edges { node { key value namespace } }
                }
              }
            }
          }
        }
        """
        
        data = run_graphql(query, {"cursor": cursor} if cursor else {})
        if not data or 'data' not in data:
            print("Failed to fetch articles. Output was:", json.dumps(data, indent=2) if data else "None")
            break
            
        connection = data['data'].get('articles')
        if not connection:
            print("No articles connection found in data:", json.dumps(data, indent=2))
            break
            
        for edge in connection['edges']:
            all_articles.append(edge['node'])
            
        has_next = connection['pageInfo']['hasNextPage']
        cursor = connection['pageInfo']['endCursor']
        print(f"Fetched {len(all_articles)} articles...")
        
    return all_articles

def fetch_products():
    all_products = []
    has_next = True
    cursor = None
    
    while has_next:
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
                images(first: 10) {
                  edges { node { url altText } }
                }
              }
            }
          }
        }
        """
        
        data = run_graphql(query, {"cursor": cursor} if cursor else {})
        if not data or 'data' not in data:
            print("Failed to fetch products. Output was:", json.dumps(data, indent=2) if data else "None")
            break
            
        connection = data['data'].get('products')
        if not connection:
            break
            
        for edge in connection['edges']:
            all_products.append(edge['node'])
            
        has_next = connection['pageInfo']['hasNextPage']
        cursor = connection['pageInfo']['endCursor']
        print(f"Fetched {len(all_products)} products...")
        
    return all_products

def main():
    print("Starting inventory collection...")
    articles = fetch_articles()
    products = fetch_products()
    
    inventory = {
        "articles": articles,
        "products": products
    }
    
    Path("inventory.json").write_text(json.dumps(inventory, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Saved {len(articles)} articles and {len(products)} products to inventory.json")

if __name__ == "__main__":
    main()
