import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup")
Q = ROOT / "queries"
OUT = ROOT / "article-repair-20260913"

blocked = {b["handle"] for b in json.loads((OUT / "NEXT-011-remaining-queue.json").read_text(encoding="utf-8"))["blocked_not_to_retry"]}
blocked.add("vostara-lightweight-breathable-baby-carrier")

prods = json.loads((Q / "published-products-now.json").read_text(encoding="utf-8"))["products"]["nodes"]
eligible = [p for p in prods if p.get("onlineStoreUrl") and p.get("status") == "ACTIVE"]

articles = []
for name in ("articles-page1.json", "articles-page2.json", "articles-page3.json"):
    data = json.loads((Q / name).read_text(encoding="utf-8"))
    page = data["blog"]["articles"]
    articles.extend(page["nodes"])
    print(name, len(page["nodes"]), "hasNext", page["pageInfo"]["hasNextPage"])

print("articles", len(articles), "published", sum(1 for a in articles if a.get("isPublished")))

by_product = defaultdict(list)
unmatched = []
for a in articles:
    mfs = {n["key"]: n["value"] for n in ((a.get("metafields") or {}).get("nodes") or []) if n.get("namespace") == "custom"}
    handle = mfs.get("related_product_handle")
    slot = mfs.get("article_slot")
    rec = {
        "id": a.get("id"),
        "title": a.get("title"),
        "handle": a.get("handle"),
        "isPublished": a.get("isPublished"),
        "tags": a.get("tags") or [],
        "tag_count": len(a.get("tags") or []),
        "has_image": bool(a.get("image")),
        "slot": slot,
        "product": handle,
    }
    if handle:
        by_product[handle].append(rec)
    else:
        unmatched.append(rec)

report = {
    "total_active_published_products": len(eligible),
    "total_articles": len(articles),
    "published_articles": sum(1 for a in articles if a.get("isPublished")),
    "unmatched_articles": len(unmatched),
    "blocked_products": sorted(blocked),
    "complete": [],
    "incomplete": [],
    "empty_eligible": [],
    "empty_blocked": [],
    "overfilled": [],
}

for p in eligible:
    h = p["handle"]
    arts = by_product.get(h, [])
    published = [a for a in arts if a.get("isPublished")]
    slots = sorted({int(a["slot"]) for a in published if str(a.get("slot") or "").isdigit()})
    row = {
        "id": p["id"],
        "title": p["title"],
        "handle": h,
        "url": p.get("onlineStoreUrl"),
        "article_count": len(published),
        "slots": slots,
        "missing_slots": [i for i in range(1, 11) if i not in slots],
        "blocked": h in blocked,
    }
    if len(published) > 10:
        report["overfilled"].append(row)
    elif len(published) == 10:
        report["complete"].append({"handle": h, "title": p["title"], "count": 10})
    elif len(published) == 0:
        if h in blocked:
            report["empty_blocked"].append({"handle": h, "title": p["title"]})
        else:
            report["empty_eligible"].append(row)
    else:
        report["incomplete"].append(row)

print("complete", len(report["complete"]))
print("incomplete")
for r in report["incomplete"]:
    print(" ", r["handle"], "have", r["article_count"], "missing", r["missing_slots"])
print("empty eligible")
for r in report["empty_eligible"]:
    print(" ", r["handle"])
print("empty blocked", len(report["empty_blocked"]))
print("overfilled", [(r["handle"], r["article_count"]) for r in report["overfilled"]])
print("unmatched", len(unmatched))
need = 0
for r in report["incomplete"] + report["empty_eligible"]:
    if not r.get("blocked"):
        need += len(r.get("missing_slots") or list(range(1, 11)))
print("articles to create", need)

(OUT / "FULL-RUN-gap-report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
print("wrote gap report")
