import json
from pathlib import Path

data = json.loads(Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\queries\published-products.json").read_text(encoding="utf-8"))
nodes = data["products"]["nodes"]
published = [
    p for p in nodes
    if p.get("status") == "ACTIVE" and p.get("publishedAt") and p.get("onlineStoreUrl")
]
print(f"active_nodes={len(nodes)}")
print(f"published_online={len(published)}")
print(f"required_articles={len(published) * 10}")
print("---")
for p in sorted(published, key=lambda x: x["title"].lower()):
    print(f"{p['handle']}\t{p['title']}")
