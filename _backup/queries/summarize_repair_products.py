import json
from pathlib import Path

data = json.loads(Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\queries\repair-products-data.json").read_text(encoding="utf-8"))
out = {}
for key, p in data.items():
    if not isinstance(p, dict) or "id" not in p:
        continue
    images = []
    for n in p.get("media", {}).get("nodes", []):
        img = n.get("image") or {}
        if img.get("url"):
            images.append({"url": img["url"], "alt": img.get("altText") or n.get("alt") or ""})
    rec = {
        "id": p["id"],
        "title": p["title"],
        "handle": p["handle"],
        "url": p.get("onlineStoreUrl"),
        "vendor": p.get("vendor"),
        "type": p.get("productType"),
        "tags": p.get("tags"),
        "description": p.get("description"),
        "options": p.get("options"),
        "collections": [c["handle"] for c in p.get("collections", {}).get("nodes", [])],
        "variant_count": len(p.get("variants", {}).get("nodes", [])),
        "metafields": [{"k": f"{m['namespace']}.{m['key']}", "v": m.get("value")} for m in p.get("metafields", {}).get("nodes", [])],
        "first_image": images[0] if images else None,
        "images": images,
    }
    out[p["handle"]] = rec
    print("==", p["title"], p["handle"])
    print(" first_image", rec["first_image"])
    print(" options", rec["options"])
    print(" desc", (rec["description"] or "")[:220])
    print(" collections", rec["collections"])
    print(" metafields", rec["metafields"])
    print()

Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\article-repair-20260913\fact-sheets.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
