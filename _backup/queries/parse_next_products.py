import json, re
from pathlib import Path
import sys
sys.stdout.reconfigure(encoding="utf-8")

data = json.loads(Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\queries\next-products.json").read_text(encoding="utf-8"))
for key, p in data.items():
    if not p:
        print(key, "NULL")
        continue
    desc = re.sub(r"\s+", " ", p.get("description") or "").strip()
    opts = "; ".join(f"{o['name']}={','.join(o['values'])}" for o in p.get("options") or [])
    cols = ",".join(c["handle"] for c in p.get("collections", {}).get("nodes", []))
    media = p.get("media", {}).get("nodes") or []
    print("=" * 60)
    print(p["title"], "|", p["handle"])
    print("vendor", p["vendor"], "type", p["productType"], "tags", p["tags"], "cols", cols)
    print("opts", opts)
    print("variants", len(p.get("variants", {}).get("nodes") or []))
    print("media", len(media))
    for m in media[:4]:
        img = m.get("image") or {}
        print(" ", img.get("width"), img.get("height"), img.get("url"))
    print("desc", desc[:400])
