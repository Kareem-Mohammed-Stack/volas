import json
from pathlib import Path

p = json.loads(Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\queries\knee-compression.json").read_text(encoding="utf-8"))["productByIdentifier"]
print("id", p["id"])
print("status", p["status"])
print("type", p["productType"])
print("tags", p["tags"])
print("vendor", p["vendor"])
print("desc", p["description"])
print("options", p["options"])
print("variants", [(v["title"], v["availableForSale"]) for v in p["variants"]["nodes"]])
print("media_count", len(p["media"]["nodes"]))
for m in p["media"]["nodes"]:
    img = m.get("image") or {}
    print(" ", img.get("width"), img.get("height"), img.get("url"))
print("metafields", p["metafields"]["nodes"])
