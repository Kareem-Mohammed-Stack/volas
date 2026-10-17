import json
import re
from pathlib import Path

src = Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\queries\repair-articles.json")
data = json.loads(src.read_text(encoding="utf-8"))
blog = data["blog"]
shop = data.get("shop", {})
arts = blog["articles"]["nodes"]
print("BLOG", blog["id"], blog["handle"])
print("SHOP", json.dumps(shop, ensure_ascii=False))
print("ARTICLES", len(arts))

backup_dir = Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\article-repair-20260913")
backup_dir.mkdir(parents=True, exist_ok=True)
(backup_dir / "articles-raw.json").write_text(json.dumps(arts, ensure_ascii=False, indent=2), encoding="utf-8")

prod_pat = re.compile(r"https://www\.volas\.net/products/([^\"'\s<]+)")
rows = []
for a in arts:
    body = a.get("body") or ""
    links = prod_pat.findall(body)
    mf = {f"{x['namespace']}.{x['key']}": x["value"] for x in a.get("metafields", {}).get("nodes", [])}
    rec = {
        "id": a["id"],
        "title": a["title"],
        "handle": a["handle"],
        "author": (a.get("author") or {}).get("name"),
        "isPublished": a.get("isPublished"),
        "publishedAt": a.get("publishedAt"),
        "summary": a.get("summary"),
        "tags": a.get("tags") or [],
        "image": a.get("image"),
        "product_links": list(dict.fromkeys(links)),
        "related_product_handle": mf.get("custom.related_product_handle"),
        "related_product_id": mf.get("custom.related_product_id"),
        "slot": mf.get("custom.article_slot"),
        "keyword": mf.get("custom.primary_keyword"),
        "public_url": f"https://www.volas.net/blogs/product-guides/{a['handle']}",
        "body_len": len(body),
    }
    rows.append(rec)
    print(f"{a['id'].rsplit('/',1)[1]}\t{a['handle']}\tlinks={links[:1]}\tmf={mf.get('custom.related_product_handle')}\tslot={mf.get('custom.article_slot')}")

(backup_dir / "article-index.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")
print("backup", backup_dir)
