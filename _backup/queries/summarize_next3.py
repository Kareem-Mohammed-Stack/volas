import json
from pathlib import Path

data = json.loads(Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\queries\next3-products-data.json").read_text(encoding="utf-8"))
out = {}
for key, p in data.items():
    if not isinstance(p, dict) or "id" not in p:
        continue
    images = []
    for n in p.get("media", {}).get("nodes", []):
        img = n.get("image") or {}
        if img.get("url"):
            images.append({
                "url": img["url"],
                "alt": img.get("altText") or n.get("alt"),
            })
    rec = {
        "id": p["id"],
        "title": p["title"],
        "handle": p["handle"],
        "status": p.get("status"),
        "url": p.get("onlineStoreUrl"),
        "vendor": p.get("vendor"),
        "type": p.get("productType"),
        "tags": p.get("tags"),
        "description": p.get("description"),
        "options": p.get("options"),
        "collections": [{"t": c["title"], "h": c["handle"]} for c in p.get("collections", {}).get("nodes", [])],
        "variants": [v["title"] for v in p.get("variants", {}).get("nodes", [])],
        "first_image": images[0]["url"] if images else None,
        "first_image_alt": images[0]["alt"] if images else None,
        "image_count": len(images),
        "metafields": [f"{m['namespace']}.{m['key']}={m.get('value')}" for m in p.get("metafields", {}).get("nodes", []) if m],
    }
    out[p["handle"]] = rec
    print("==", rec["title"])
    print(" handle", rec["handle"])
    print(" status", rec["status"], "url", rec["url"])
    print(" options", rec["options"])
    print(" variants", rec["variants"])
    print(" collections", rec["collections"])
    print(" first", rec["first_image"])
    print(" desc", (rec["description"] or "").encode("ascii", "replace").decode())
    print()

Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\article-repair-20260913\next3-fact-sheets.json").write_text(
    json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8"
)
