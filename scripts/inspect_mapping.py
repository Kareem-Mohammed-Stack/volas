import sys
import json
import re
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')

products = json.loads(Path('scripts/all_store_products.json').read_text(encoding='utf-8'))
articles = json.loads(Path('scripts/all_store_articles.json').read_text(encoding='utf-8'))

print(f"Loaded {len(products)} products and {len(articles)} articles.")

# Create product lookup dict by handle and by title tokens
prod_by_handle = {p['handle']: p for p in products}

# Also let's check fact-sheets for richer product features / descriptions if available
fact_sheets = {}
for p in Path('_backup/article-repair-20260913').glob('*fact-sheets*.json'):
    try:
        data = json.loads(p.read_text(encoding='utf-8'))
        for k, v in data.items():
            if k not in fact_sheets:
                fact_sheets[k] = v
    except Exception as e:
        pass

print(f"Loaded {len(fact_sheets)} fact sheets.")

# Check how articles map to products
# Let's inspect the first 20 articles and see how they can be matched
matched = 0
unmatched = []

for art in articles:
    title = art['title']
    handle = art['handle']
    body = art.get('body', '')
    
    # Try finding matching product
    best_prod = None
    
    # 1. Check exact handle match or partial handle match in prod_by_handle
    for ph, prod in prod_by_handle.items():
        if ph in handle or handle in ph:
            best_prod = prod
            break
            
    # 2. Check title similarities
    if not best_prod:
        # check if product title is in article title
        for ph, prod in prod_by_handle.items():
            # remove common words
            p_words = set(re.findall(r'\w+', prod['title'].lower())) - {'volas', 'the', 'and', 'with', 'for', 'in', 'to', 'a', 'of'}
            a_words = set(re.findall(r'\w+', title.lower()))
            if len(p_words) > 0 and len(p_words.intersection(a_words)) / len(p_words) >= 0.5:
                best_prod = prod
                break

    # 3. Check product links inside article body
    if not best_prod and body:
        m = re.search(r'/products/([a-zA-Z0-9_\-%]+)', body)
        if m:
            ph = m.group(1).lower()
            if ph in prod_by_handle:
                best_prod = prod_by_handle[ph]

    if best_prod:
        matched += 1
    else:
        unmatched.append((art['id'], title, handle))

print(f"Matched {matched}/{len(articles)} articles to products automatically.")
print(f"Unmatched count: {len(unmatched)}")
if unmatched[:10]:
    print("Sample unmatched:")
    for uid, utitle, uhandle in unmatched[:10]:
        print(f"  - [{uhandle}] {utitle}")
