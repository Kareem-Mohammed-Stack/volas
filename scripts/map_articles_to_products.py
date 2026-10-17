import sys
import json
import re
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')

products = json.loads(Path('scripts/compiled_product_db.json').read_text(encoding='utf-8'))
articles = json.loads(Path('scripts/all_store_articles.json').read_text(encoding='utf-8'))

# Find handles containing vitality and therawrap
vitality_handle = None
therawrap_handle = None
for k in products:
    if "vitality" in k:
        vitality_handle = k
    if "therawrap" in k:
        therawrap_handle = k

print(f"Vitality handle in DB: {vitality_handle}")
print(f"TheraWrap handle in DB: {therawrap_handle}")

EXPLICIT_OVERRIDES = {
    "how-to-choose-mattress-topper-size": "bamboo-mattress-topper",
    "what-a-neck-comfort-device-is-for": vitality_handle,
    "how-to-put-on-u-shaped-neck-device": vitality_handle,
    "therawrap-circulation-wording": therawrap_handle,
    "therawrap-daily-use": therawrap_handle,
    "how-to-wear-therawrap": therawrap_handle,
    "therawrap-photo-versus-listed-lights": therawrap_handle,
}

def normalize_key(s):
    return re.sub(r'[^a-z0-9]', '', s.lower())

prod_keys = {normalize_key(k): k for k in products.keys()}

mapped_articles = []
unmapped = []

for art in articles:
    aid = art['id']
    handle = art['handle']
    title = art['title']
    body = art.get('body', '')
    
    matched_product_handle = None
    
    # 1. Check explicit overrides
    if handle in EXPLICIT_OVERRIDES:
        matched_product_handle = EXPLICIT_OVERRIDES[handle]
    
    # 2. Check direct handle or normalized handle match
    if not matched_product_handle:
        if handle in products:
            matched_product_handle = handle
        elif normalize_key(handle) in prod_keys:
            matched_product_handle = prod_keys[normalize_key(handle)]
            
    # 3. Check product handles contained in article handle
    if not matched_product_handle:
        # Sort product handles by length descending so longer matches take precedence
        sorted_handles = sorted(products.keys(), key=len, reverse=True)
        for ph in sorted_handles:
            if ph in handle:
                matched_product_handle = ph
                break
                
    # 4. Check links in body
    if not matched_product_handle and body:
        m = re.search(r'/products/([a-zA-Z0-9_\-%]+)', body)
        if m:
            ph = m.group(1).lower()
            if ph in products:
                matched_product_handle = ph
            elif normalize_key(ph) in prod_keys:
                matched_product_handle = prod_keys[normalize_key(ph)]
                
    # 5. Check product title similarities
    if not matched_product_handle:
        for ph, p in products.items():
            p_words = set(re.findall(r'\w+', p['title'].lower())) - {'volas', 'the', 'and', 'with', 'for', 'in', 'to', 'a', 'of', '20'}
            a_words = set(re.findall(r'\w+', (title + " " + handle).lower()))
            if len(p_words) > 0 and len(p_words.intersection(a_words)) / len(p_words) >= 0.5:
                matched_product_handle = ph
                break

    # Fallback to closest match
    if not matched_product_handle:
        for ph in products:
            norm_ph = normalize_key(ph)
            norm_h = normalize_key(handle)
            if norm_ph in norm_h or norm_h in norm_ph:
                matched_product_handle = ph
                break

    if matched_product_handle and matched_product_handle in products:
        mapped_articles.append({
            'article_id': aid,
            'article_handle': handle,
            'current_title': title,
            'current_blog': art.get('blog', {}).get('handle', 'product-guides'),
            'product_handle': matched_product_handle,
            'product_title': products[matched_product_handle]['title'],
            'product_url': products[matched_product_handle]['url'],
            'product_image': products[matched_product_handle]['images'][0]['url'],
            'product_image_alt': products[matched_product_handle]['images'][0]['altText']
        })
    else:
        unmapped.append({'id': aid, 'handle': handle, 'title': title})

print(f"Total articles mapped: {len(mapped_articles)} / {len(articles)}")
print(f"Unmapped: {len(unmapped)}")
if unmapped:
    print("Unmapped articles:", unmapped)

Path("scripts/mapped_articles.json").write_text(json.dumps(mapped_articles, indent=2, ensure_ascii=False), encoding="utf-8")
print("Saved mapping to scripts/mapped_articles.json")
