import json
from pathlib import Path
import sys

sys.stdout.reconfigure(encoding="utf-8")
p = json.loads(Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\queries\first-product.json").read_text(encoding="utf-8"))["product"]
print("title", p["title"])
print("handle", p["handle"])
print("vendor", p["vendor"])
print("type", p["productType"])
print("tags", p["tags"])
print("desc", p["description"])
print("options", p["options"])
print("collections", [c["handle"] for c in p["collections"]["nodes"]])
print("variant_count", len(p["variants"]["nodes"]))
print("variants", [v["title"] for v in p["variants"]["nodes"][:20]])
feat = p.get("featuredMedia") or {}
img = feat.get("image") or {}
print("featured", img.get("width"), img.get("height"), img.get("url"))
print("media")
for m in p["media"]["nodes"]:
    i = m.get("image") or {}
    print(" ", i.get("width"), i.get("height"), i.get("url"))
print("metafields")
for m in p["metafields"]["nodes"]:
    val = m["value"]
    if len(val) > 160:
        val = val[:160] + "..."
    print(f"  {m['namespace']}.{m['key']}={val}")
