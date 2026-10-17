import sys
import json
import re
import html
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')

# Load products from store
products = json.loads(Path('scripts/all_store_products.json').read_text(encoding='utf-8'))

# Load fact sheets
fact_sheets = {}
for p in Path('_backup/article-repair-20260913').glob('*fact-sheets*.json'):
    try:
        data = json.loads(p.read_text(encoding='utf-8'))
        for k, v in data.items():
            if k not in fact_sheets:
                fact_sheets[k] = v
    except Exception:
        pass

# Build a comprehensive product database
product_db = {}

def clean_html(raw_html):
    if not raw_html:
        return ""
    clean = re.sub(r'<[^>]+>', ' ', raw_html)
    clean = html.unescape(clean)
    clean = re.sub(r'\s+', ' ', clean).strip()
    return clean

for p in products:
    handle = p['handle'].strip().lower()
    title = p['title'].strip()
    desc_raw = p.get('description', '') or clean_html(p.get('descriptionHtml', ''))
    
    # Images
    images = []
    if p.get('featuredImage') and p['featuredImage'].get('url'):
        images.append({
            'url': p['featuredImage']['url'],
            'altText': p['featuredImage'].get('altText') or title
        })
    if p.get('images') and p['images'].get('edges'):
        for e in p['images']['edges']:
            node = e['node']
            if node.get('url') and not any(img['url'] == node['url'] for img in images):
                images.append({
                    'url': node['url'],
                    'altText': node.get('altText') or title
                })
                
    # Fallback to fact sheet if available
    fs = fact_sheets.get(handle) or {}
    if not images and fs.get('image'):
        images.append({
            'url': fs['image'],
            'altText': fs.get('image_alt') or title
        })
        
    features = []
    if fs.get('features'):
        features = fs['features']
    elif fs.get('bullet_points'):
        features = fs['bullet_points']
    elif desc_raw:
        # Extract sentences from description
        sentences = [s.strip() for s in re.split(r'[.\n•\-]+', desc_raw) if len(s.strip()) > 15]
        features = sentences[:6]

    product_db[handle] = {
        'id': p['id'],
        'title': title,
        'handle': handle,
        'url': f"https://www.volas.net/products/{handle}",
        'description': desc_raw,
        'images': images,
        'features': features,
        'tags': p.get('tags', []),
        'variants': [v['node'] for v in p.get('variants', {}).get('edges', [])]
    }

print(f"Compiled comprehensive product DB with {len(product_db)} products.")
Path("scripts/compiled_product_db.json").write_text(json.dumps(product_db, indent=2, ensure_ascii=False), encoding="utf-8")
print("Saved to scripts/compiled_product_db.json")
