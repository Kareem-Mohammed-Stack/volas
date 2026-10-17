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

rep = json.loads((base / "next8" / "NEXT-008-report.json").read_text(encoding="utf-8"))
new_h = [p["handle"] for p in rep["published"]]
missing = [h for h in new_h if h not in {n["handle"] for n in nodes}]
print("next8 in live", 50 - len(missing), "missing", missing)

(base / "live-handles-after-next8.json").write_text(json.dumps(nodes, ensure_ascii=False, indent=2), encoding="utf-8")
(base / "live-handles.json").write_text(json.dumps(nodes, ensure_ascii=False, indent=2), encoding="utf-8")

queue = {
    "after_batch": "NEXT-008",
    "live_published": len(nodes),
    "required_total": 800,
    "remaining": 800 - len(nodes),
    "blocked_not_to_retry": [
        {"handle": "sollora-rainbow-teenie-stress-relief-ball", "reason": "Third-party branded packaging."},
        {"handle": "sollora-pet-spray-massage-comb-cat-steam-comb-hair-comb", "reason": "First image is a human hairbrush, not a pet steam comb."},
        {"handle": "sollora-hair-washing-brush-and-shampoo-comb", "reason": "Third-party brand in title; handle mismatch."},
        {"handle": "clearvision™-glass-oil-film-remove", "reason": "Third-party branded packaging."},
        {"handle": "retinol-seruretinol-serumm", "reason": "Third-party branded serum packaging."},
        {"handle": "nox™-instant-sinus-amp-pressure-relief", "reason": "Title is sinus relief; first photo is earplugs. Unidentifiable plus treatment title."},
        {"handle": "vitamin", "reason": "Generic title; first image is third-party supplement packaging."},
    ],
    "next_resume": {
        "product_id": "gid://shopify/Product/16492630966621",
        "handle": "portable-dual-layer-jewelry-storage-box",
        "title": "Volas Portable Dual Layer Jewelry Storage Box",
        "done_slots": [1, 2, 3],
        "resume_slot": 4,
        "remaining_slots": 7,
    },
    "next_products_after_jewelry": [
        {
            "product_id": "gid://shopify/Product/16492631064925",
            "handle": "girls-faux-fur-hooded-coat",
            "title": "Volas Girls Faux Fur Hooded Coat",
            "note": "Color Purple/Pink/Red/White. Listing says babies and toddlers. First photo is a purple bunny-ear coat.",
        },
        {
            "product_id": "gid://shopify/Product/16492631163229",
            "handle": "advanced-joint-support-formula",
            "title": "Volas Advanced Joint Support Formula",
            "note": "Inspect or block. Supplement / treatment-style title.",
        },
        {
            "product_id": "gid://shopify/Product/16492631392605",
            "handle": "remote-control-color-changing-jellyfish-usb-night-light",
            "title": "Volas Remote Control Color Changing Jellyfish USB Night Light",
        },
    ],
}
(base / "NEXT-008-remaining-queue.json").write_text(json.dumps(queue, ensure_ascii=False, indent=2), encoding="utf-8")
print("remaining", queue["remaining"])
