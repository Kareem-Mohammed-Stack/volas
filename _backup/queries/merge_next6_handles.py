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

rep = json.loads((base / "next6" / "NEXT-006-report.json").read_text(encoding="utf-8"))
new_h = [p["handle"] for p in rep["published"]]
live_h = {n["handle"] for n in nodes}
missing = [h for h in new_h if h not in live_h]
print("next6 in live", 50 - len(missing), "missing", missing)
print("public not 200", [p["handle"] for p in rep["published"] if p.get("public_status") != 200])

(base / "live-handles-after-next6.json").write_text(json.dumps(nodes, ensure_ascii=False, indent=2), encoding="utf-8")
(base / "live-handles.json").write_text(json.dumps(nodes, ensure_ascii=False, indent=2), encoding="utf-8")

queue = {
    "after_batch": "NEXT-006",
    "live_published": len(nodes),
    "required_total": 800,
    "remaining": 800 - len(nodes),
    "blocked_not_to_retry": [
        {
            "handle": "sollora-rainbow-teenie-stress-relief-ball",
            "product_id": "gid://shopify/Product/16492628312413",
            "reason": "First image is third-party branded packaging (NeeDoh / Schylling). Do not name those brands.",
        },
        {
            "handle": "sollora-pet-spray-massage-comb-cat-steam-comb-hair-comb",
            "product_id": "gid://shopify/Product/16492628902237",
            "reason": "First image is a human hairbrush plus GREENPLANTSTDS card, not a pet steam comb.",
        },
        {
            "handle": "sollora-hair-washing-brush-and-shampoo-comb",
            "product_id": "gid://shopify/Product/16492629066077",
            "title": "Volas Neakasa P1 Pro Pet Grooming Clipper",
            "reason": "Shopify title uses a third-party brand. Handle is a hair-washing brush, not a clipper. Do not name that brand.",
        },
    ],
    "next_resume": {
        "product_id": "gid://shopify/Product/16492629459293",
        "handle": "sollora-led-nail-lamp-with-red-light-technology",
        "title": "Volas LED Nail Lamp with Red Light Technology",
        "done_slots": [1, 2, 3],
        "resume_slot": 4,
        "remaining_slots": 7,
        "note": "First photo shows OEM text on the lamp. Do not name that mark in body or tags.",
    },
    "next_products_after_nail": [
        {
            "product_id": "gid://shopify/Product/16492629557597",
            "handle": "sollora-multifunctional-wireless-electric-cleaning-brush-with-voice-prompt",
            "title": "Volas Multifunctional Wireless Electric Cleaning Brush with Voice Prompt",
        },
        {
            "product_id": "gid://shopify/Product/16492629655901",
            "handle": "sollora-hair-washing-brush-and-shampoo-comb-1",
            "title": "Volas Hair-washing brush and shampoo comb",
            "note": "Inspect before writing. This is a different product from the blocked Neakasa listing.",
        },
        {
            "product_id": "gid://shopify/Product/16492629754205",
            "handle": "vostora-cinema-immersion-tv-backlight",
            "title": "Volas Cinema Immersion TV Backlight",
        },
    ],
}
(base / "NEXT-006-remaining-queue.json").write_text(json.dumps(queue, ensure_ascii=False, indent=2), encoding="utf-8")
print("remaining", queue["remaining"])
