import json
from pathlib import Path

data = json.loads(Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\queries\progress.json").read_text(encoding="utf-8"))
arts = data["blog"]["articles"]["nodes"]
prods = [p for p in data["products"]["nodes"] if p.get("status") == "ACTIVE" and p.get("publishedAt") and p.get("onlineStoreUrl")]
prods = sorted(prods, key=lambda p: int(p["id"].rsplit("/", 1)[1]))
print(f"articles={len(arts)} products={len(prods)} required={len(prods)*10}")
print("EXISTING")
for a in arts:
    m = {f"{x['namespace']}.{x['key']}": x["value"] for x in a.get("metafields", {}).get("nodes", [])}
    print(f"{a['handle']}\tpublished={a['isPublished']}\tslot={m.get('custom.article_slot')}\tproduct={m.get('custom.related_product_handle')}\timg={bool(a.get('image'))}\ttags={len(a.get('tags') or [])}")
print("QUEUE")
for p in prods[:12]:
    print(p["id"], p["handle"], p["title"])
