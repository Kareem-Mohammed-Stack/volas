import json
from pathlib import Path

raw = json.loads(Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\queries\next7-products-data.json").read_text(encoding="utf-8"))
out = {}
for key, p in raw.items():
    if not isinstance(p, dict) or "handle" not in p:
        continue
    media = []
    for n in (p.get("media") or {}).get("nodes") or []:
        img = (n or {}).get("image") or {}
        if img.get("url"):
            media.append({
                "url": img["url"],
                "alt": img.get("altText") or n.get("alt"),
                "w": img.get("width"),
                "h": img.get("height"),
            })
    feat = ((p.get("featuredMedia") or {}).get("image") or {})
    out[p["handle"]] = {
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
        "collections": [{"t": n["title"], "h": n["handle"]} for n in (p.get("collections") or {}).get("nodes") or []],
        "variants": [n["title"] for n in (p.get("variants") or {}).get("nodes") or []],
        "featured": feat.get("url"),
        "featured_wh": [feat.get("width"), feat.get("height")],
        "media": media,
        "image_count": len(media),
    }

path = Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\article-repair-20260913\next7-fact-sheets.json")
path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
for h, f in out.items():
    print("=" * 60)
    print(f["title"])
    print(h, f["id"])
    print("url", f["url"])
    print("opts", f["options"])
    print("cols", f["collections"])
    print("vars", f["variants"])
    print("desc", (f["description"] or "")[:600])
    print("feat", f["featured"], f["featured_wh"])
    print("images", f["image_count"])
    for i, m in enumerate(f["media"][:5], 1):
        print(f"  {i}", m["w"], m["h"], (m["url"] or "")[-90:])
