import json
from pathlib import Path

base = Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\article-repair-20260913")


def find_blog(obj):
    if isinstance(obj, dict):
        if "blog" in obj and isinstance(obj["blog"], dict) and "articles" in obj["blog"]:
            return obj["blog"]
        for val in obj.values():
            found = find_blog(val)
            if found:
                return found
    return None


p1 = find_blog(json.loads((base / "live-handles-page1.json").read_text(encoding="utf-8")))
p2 = find_blog(json.loads((base / "live-handles-page2.json").read_text(encoding="utf-8")))
nodes = p1["articles"]["nodes"] + p2["articles"]["nodes"]
print("page2", len(p2["articles"]["nodes"]), p2["articles"]["pageInfo"])
print("total", len(nodes), "unpublished", sum(1 for n in nodes if not n.get("isPublished")), "unique", len({n["handle"] for n in nodes}))

rep = json.loads((base / "next7" / "NEXT-007-report.json").read_text(encoding="utf-8"))
new_h = [p["handle"] for p in rep["published"]]
live_h = {n["handle"] for n in nodes}
missing = [h for h in new_h if h not in live_h]
print("next7 in live", 50 - len(missing), "missing", missing)

(base / "live-handles-after-next7.json").write_text(json.dumps(nodes, ensure_ascii=False, indent=2), encoding="utf-8")
(base / "live-handles.json").write_text(json.dumps(nodes, ensure_ascii=False, indent=2), encoding="utf-8")

queue = {
    "after_batch": "NEXT-007",
    "live_published": len(nodes),
    "required_total": 800,
    "remaining": 800 - len(nodes),
    "blocked_not_to_retry": [
        {
            "handle": "sollora-rainbow-teenie-stress-relief-ball",
            "product_id": "gid://shopify/Product/16492628312413",
            "reason": "First image is third-party branded packaging.",
        },
        {
            "handle": "sollora-pet-spray-massage-comb-cat-steam-comb-hair-comb",
            "product_id": "gid://shopify/Product/16492628902237",
            "reason": "First image is a human hairbrush plus unrelated card text, not a pet steam comb.",
        },
        {
            "handle": "sollora-hair-washing-brush-and-shampoo-comb",
            "product_id": "gid://shopify/Product/16492629066077",
            "reason": "Shopify title uses a third-party brand. Handle is a hair-washing brush, not a clipper.",
        },
        {
            "handle": "clearvision™-glass-oil-film-remove",
            "product_id": "gid://shopify/Product/16492629983581",
            "reason": "First image is third-party branded packaging. Do not name that brand.",
        },
        {
            "handle": "retinol-seruretinol-serumm",
            "product_id": "gid://shopify/Product/16492630081885",
            "reason": "First image is third-party branded serum packaging. Do not name that brand.",
        },
    ],
    "next_resume": {
        "product_id": "gid://shopify/Product/16492630212957",
        "handle": "medieval-style-rabbit-family-figurine",
        "title": "Volas Portable Adjustable Telescopic Folding Stool",
        "done_slots": [1, 2, 3],
        "resume_slot": 4,
        "remaining_slots": 7,
        "note": "URL handle does not match the stool title. Keep linking to the live product URL.",
    },
    "next_products_after_stool": [
        {
            "product_id": "gid://shopify/Product/16492630311261",
            "handle": "piece-maltose-stress-relief-toys-set",
            "title": "Volas Piece Maltose Stress Relief Toys Set",
            "note": "First photo is a squishy gift box. Pets collection. Inspect again before writing.",
        },
        {
            "product_id": "gid://shopify/Product/16492630442333",
            "handle": "ankle-balance-board",
            "title": "Volas Ankle Balance Board",
            "note": "First photo is a folding two-pad board, not a classic wobble board. Listing uses recovery wording. Inspect or block.",
        },
    ],
}
(base / "NEXT-007-remaining-queue.json").write_text(json.dumps(queue, ensure_ascii=False, indent=2), encoding="utf-8")
print("remaining", queue["remaining"])
