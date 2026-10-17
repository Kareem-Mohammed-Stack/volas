import json
import urllib.request
from pathlib import Path

raw = json.loads(Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\queries\next8-products-data.json").read_text(encoding="utf-8"))
img_dir = Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\article-repair-20260913\next8-images")
img_dir.mkdir(parents=True, exist_ok=True)
out = {}
for key, p in raw.items():
    if not isinstance(p, dict) or "handle" not in p:
        continue
    if p["handle"] in out:
        continue
    media = []
    for n in (p.get("media") or {}).get("nodes") or []:
        img = (n or {}).get("image") or {}
        if img.get("url"):
            media.append({"url": img["url"], "w": img.get("width"), "h": img.get("height")})
    feat = ((p.get("featuredMedia") or {}).get("image") or {})
    out[p["handle"]] = {
        "id": p["id"],
        "title": p["title"],
        "handle": p["handle"],
        "status": p.get("status"),
        "url": p.get("onlineStoreUrl"),
        "description": p.get("description"),
        "options": p.get("options"),
        "collections": [{"t": n["title"], "h": n["handle"]} for n in (p.get("collections") or {}).get("nodes") or []],
        "variants": [n["title"] for n in (p.get("variants") or {}).get("nodes") or []],
        "featured": feat.get("url"),
        "image_count": len(media),
        "media": media[:6],
    }

path = Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\article-repair-20260913\next8-fact-sheets.json")
path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
for i, (h, f) in enumerate(out.items(), 1):
    print("=" * 60)
    print(f["title"])
    print(h, f["id"])
    print("url", f["url"])
    print("opts", f["options"])
    print("cols", f["collections"])
    print("vars", f["variants"][:12], "count", len(f["variants"]))
    print("desc", (f["description"] or "")[:700])
    print("feat", f["featured"])
    print("images", f["image_count"])
    if f["featured"]:
        name = f"{i:02d}.jpg"
        urllib.request.urlretrieve(f["featured"], img_dir / name)
        print("saved", name, (img_dir / name).stat().st_size)
