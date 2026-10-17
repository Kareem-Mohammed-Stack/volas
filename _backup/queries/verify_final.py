import json
import urllib.error
import urllib.request
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

Q = Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\queries")
OUT = Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\article-repair-20260913")

blocked = {b["handle"] for b in json.loads((OUT / "NEXT-011-remaining-queue.json").read_text(encoding="utf-8"))["blocked_not_to_retry"]}
blocked.add("vostara-lightweight-breathable-baby-carrier")

prods = json.loads((Q / "published-products-now.json").read_text(encoding="utf-8"))["products"]["nodes"]
articles = []
for name in ("verify-articles-page1.json", "verify-articles-page2.json", "verify-articles-page3.json"):
    articles.extend(json.loads((Q / name).read_text(encoding="utf-8"))["blog"]["articles"]["nodes"])

by_product = defaultdict(list)
issues = []
handles = []
for a in articles:
    mfs = {n["key"]: n["value"] for n in ((a.get("metafields") or {}).get("nodes") or []) if n.get("namespace") == "custom"}
    prod = mfs.get("related_product_handle")
    slot = mfs.get("article_slot")
    rec = {
        "id": a.get("id"),
        "title": a.get("title"),
        "handle": a.get("handle"),
        "url": f"https://www.volas.net/blogs/product-guides/{a.get('handle')}",
        "isPublished": a.get("isPublished"),
        "tags": a.get("tags") or [],
        "tag_count": len(a.get("tags") or []),
        "has_image": bool(a.get("image")),
        "image_alt": (a.get("image") or {}).get("altText"),
        "slot": slot,
        "product": prod,
        "content_system": mfs.get("content_system"),
    }
    handles.append(a.get("handle"))
    if not a.get("id"):
        issues.append({"handle": a.get("handle"), "issue": "missing id"})
    if not a.get("isPublished"):
        issues.append({"handle": a.get("handle"), "issue": "not published"})
    if rec["tag_count"] != 10:
        issues.append({"handle": a.get("handle"), "issue": f"tag_count {rec['tag_count']}"})
    if not rec["has_image"]:
        issues.append({"handle": a.get("handle"), "issue": "missing image"})
    if rec["content_system"] != "volas-product-guides":
        issues.append({"handle": a.get("handle"), "issue": f"content_system {rec['content_system']}"})
    if not prod:
        issues.append({"handle": a.get("handle"), "issue": "missing related_product_handle"})
    else:
        by_product[prod].append(rec)

dup_handles = [h for h, c in Counter(handles).items() if c > 1]
if dup_handles:
    issues.append({"issue": "duplicate handles", "handles": dup_handles})

prod_by_handle = {p["handle"]: p for p in prods}
complete = []
incomplete = []
skipped_blocked = []
needs_merchant = []
for p in prods:
    h = p["handle"]
    arts = by_product.get(h, [])
    published = [x for x in arts if x.get("isPublished")]
    slots = sorted({int(x["slot"]) for x in published if str(x.get("slot") or "").isdigit()})
    if h in blocked:
        skipped_blocked.append({"handle": h, "title": p["title"], "article_count": len(published), "reason": "blocked / not eligible"})
        if published:
            issues.append({"handle": h, "issue": f"blocked product has {len(published)} articles"})
        continue
    if len(published) == 10 and slots == list(range(1, 11)):
        complete.append({"handle": h, "title": p["title"], "id": p["id"], "articles": published})
    else:
        incomplete.append({"handle": h, "title": p["title"], "count": len(published), "slots": slots})

new_report = json.loads((OUT / "full012" / "FULL-012-report.json").read_text(encoding="utf-8"))


def check_url(url):
    req = urllib.request.Request(url, method="GET", headers={"User-Agent": "VolasBlogBot/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            return url, resp.status, 200 <= resp.status < 400
    except urllib.error.HTTPError as e:
        return url, e.code, False
    except Exception as e:
        return url, str(e), False


# Check all article URLs, batched
public_fail = []
public_ok = 0
urls = [f"https://www.volas.net/blogs/product-guides/{h}" for h in handles]
with ThreadPoolExecutor(max_workers=12) as ex:
    futs = [ex.submit(check_url, u) for u in urls]
    for fut in as_completed(futs):
        url, status, ok = fut.result()
        if ok:
            public_ok += 1
        else:
            public_fail.append({"url": url, "status": status})

inventory = []
for row in complete:
    for a in row["articles"]:
        inventory.append({
            "product_handle": row["handle"],
            "product_title": row["title"],
            "article_id": a["id"],
            "article_title": a["title"],
            "article_handle": a["handle"],
            "public_url": a["url"],
            "slot": a["slot"],
            "tag_count": a["tag_count"],
            "has_image": a["has_image"],
            "isPublished": a["isPublished"],
        })

final = {
    "total_active_published_products": len(prods),
    "eligible_products": len(complete) + len(incomplete),
    "completed_products": len(complete),
    "incomplete_products": incomplete,
    "skipped_blocked_products": skipped_blocked,
    "needs_merchant_information": needs_merchant,
    "total_articles": len(articles),
    "published_articles": sum(1 for a in articles if a.get("isPublished")),
    "duplicate_handles": dup_handles,
    "quality_issues": issues,
    "public_url_ok": public_ok,
    "public_url_fail": public_fail,
    "new_articles_this_run": new_report.get("published_count"),
    "new_article_ids": [p.get("id") for p in new_report.get("published") or []],
}

(OUT / "FINAL-INVENTORY.json").write_text(json.dumps({
    "summary": {k: final[k] for k in final if k != "skipped_blocked_products"},
    "skipped_blocked_products": skipped_blocked,
    "articles": inventory,
}, ensure_ascii=False, indent=2), encoding="utf-8")
(OUT / "FINAL-VERIFICATION.json").write_text(json.dumps(final, ensure_ascii=False, indent=2), encoding="utf-8")

print("products", len(prods))
print("eligible complete", len(complete))
print("incomplete", incomplete)
print("blocked skipped", len(skipped_blocked))
print("articles", len(articles), "published", final["published_articles"])
print("dup handles", dup_handles)
print("quality issues", len(issues))
print("public ok", public_ok, "fail", len(public_fail))
print("new this run", final["new_articles_this_run"])
if issues[:8]:
    print("sample issues", issues[:8])
if public_fail[:5]:
    print("sample url fail", public_fail[:5])
