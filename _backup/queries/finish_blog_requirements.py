import html
import json
import re
import subprocess
import time
from pathlib import Path

import update_articles_factual as up

UPDATER_PID = 25364
BLOG_ID = "gid://shopify/Blog/134276481373"
ROOT = up.ROOT / "finish"
ROOT.mkdir(parents=True, exist_ok=True)
REPORT = ROOT / "final-report.json"
IMAGE_PROGRESS = ROOT / "images.json"
CREATE_PROGRESS = ROOT / "created.json"
ARTICLES = up.ARTICLE_CACHE

ANGLES = [
    "{title} product details",
    "Options listed for {title}",
    "Variants for {title}",
    "What the {title} listing includes",
    "{title} choices on the product page",
    "Published details for {title}",
    "{title} available options",
    "Facts from the {title} listing",
    "{title} product page guide",
    "Listed choices for {title}",
]


def pid_alive(pid: int) -> bool:
    proc = subprocess.run(["tasklist", "/FI", f"PID eq {pid}"], capture_output=True, text=True)
    return str(pid) in (proc.stdout or "")


def load_json(path: Path, default):
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return default


def wait_for_updater():
    script = up.QUERIES / "update_articles_factual.py"
    while pid_alive(UPDATER_PID):
        progress = load_json(up.PROGRESS, {"updated": [], "failed": [], "skipped": []})
        print(f"updater alive=True updated={len(progress.get('updated') or [])}", flush=True)
        time.sleep(30)
    progress = load_json(up.PROGRESS, {"updated": [], "failed": [], "skipped": []})
    done = len(set(progress.get("updated") or []))
    if done < 580:
        print(f"resuming remaining posts once, updated={done}", flush=True)
        subprocess.run(["python", str(script)], cwd=str(up.QUERIES))
        progress = load_json(up.PROGRESS, {"updated": [], "failed": [], "skipped": []})
    return progress


def strip_body(body: str, has_featured: bool) -> str:
    if not body:
        return body or ""
    first = True

    def keep_one(match):
        nonlocal first
        if first:
            first = False
            return match.group(0)
        return ""

    return re.sub(r"<p>\s*<img[^>]*>\s*</p>|<img[^>]*>", keep_one, body, flags=re.I)


def fetch_bodies(ids: list[str]) -> list[dict]:
    query = up.write_query(
        "article-bodies.graphql",
        """query Bodies($ids: [ID!]!) {
  nodes(ids: $ids) {
    ... on Article { id body image { url } }
  }
}""",
    )
    found = []
    for index in range(0, len(ids), 50):
        chunk = ids[index:index + 50]
        var = ROOT / "body-vars.json"
        var.write_text(json.dumps({"ids": chunk}), encoding="utf-8")
        data = up.payload(up.run_cli(query, ROOT / "body-result.json", var))
        found.extend([node for node in data.get("nodes") or [] if node and node.get("id")])
        time.sleep(0.3)
    return found


def one_image_pass(article_ids: list[str]) -> dict:
    state = load_json(IMAGE_PROGRESS, {"updated": [], "failed": []})
    done = set(state["updated"])
    pending = [article_id for article_id in article_ids if article_id not in done]
    print(f"image pass pending={len(pending)}", flush=True)
    for node in fetch_bodies(pending):
        featured = bool((node.get("image") or {}).get("url"))
        body = strip_body(node.get("body") or "", featured)
        if body == (node.get("body") or ""):
            state["updated"].append(node["id"])
            IMAGE_PROGRESS.write_text(json.dumps(state), encoding="utf-8")
            continue
        var = ROOT / "image-vars.json"
        var.write_text(json.dumps({"id": node["id"], "article": {"body": body}}, ensure_ascii=False), encoding="utf-8")
        result = up.payload(up.run_cli(up.QUERIES / "article-update.graphql", ROOT / "image-result.json", var, mutate=True))
        errors = ((result.get("articleUpdate") or {}).get("userErrors")) or []
        if errors or "articleUpdate" not in result:
            state["failed"].append({"id": node["id"], "errors": errors or result})
            print("IMAGE FAIL", node["id"], errors or result, flush=True)
        else:
            state["updated"].append(node["id"])
            print("IMAGE OK", node["id"], flush=True)
        IMAGE_PROGRESS.write_text(json.dumps(state), encoding="utf-8")
        time.sleep(0.35)
    return state


def fetch_products() -> list[dict]:
    query = up.write_query(
        "active-products.graphql",
        """query Products($cursor: String) {
  products(first: 50, after: $cursor, query: "status:active") {
    pageInfo { hasNextPage endCursor }
    nodes { id handle title }
  }
}""",
    )
    products = []
    cursor = None
    while True:
        var = ROOT / "products-vars.json"
        var.write_text(json.dumps({"cursor": cursor}), encoding="utf-8")
        data = up.payload(up.run_cli(query, ROOT / "products-result.json", var))
        block = data.get("products") or {}
        products.extend(block.get("nodes") or [])
        page = block.get("pageInfo") or {}
        if not page.get("hasNextPage"):
            break
        cursor = page.get("endCursor")
    return products


def slug(value: str) -> str:
    value = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return value[:70] or "product-guide"


def create_missing(articles: list[dict]) -> dict:
    state = load_json(CREATE_PROGRESS, {"created": [], "failed": []})
    created_ids = set(state["created"])
    by_product = {}
    handles = set()
    for article in articles:
        handles.add(article["handle"])
        key = article.get("product_id")
        if key:
            by_product.setdefault(key, []).append(article)
    products = fetch_products()
    cache = {}
    if up.PRODUCT_CACHE.exists():
        cache = json.loads(up.PRODUCT_CACHE.read_text(encoding="utf-8"))
    missing_products = 0
    for product in products:
        existing = by_product.get(product["id"], [])
        need = 10 - len(existing)
        if need <= 0:
            continue
        missing_products += 1
        full = up.fetch_product(product["id"], cache)
        if not full:
            state["failed"].append({"id": product["id"], "reason": "product missing"})
            continue
        used_slots = {item.get("slot") for item in existing}
        slot = 0
        made = 0
        while made < need and slot < 30:
            if slot in used_slots:
                slot += 1
                continue
            title = ANGLES[slot % len(ANGLES)].format(title=full["title"])
            handle = slug(f"{full['handle']}-guide-{slot}")
            suffix = 2
            while handle in handles:
                handle = slug(f"{full['handle']}-guide-{slot}-{suffix}")
                suffix += 1
            article = {"slot": slot, "keyword": full["title"], "title": title, "handle": handle}
            composed = up.compose(full, article)
            tags = [full["title"], "Volas", full["handle"].replace("-", " ")]
            payload = {
                "blogId": BLOG_ID,
                "title": title,
                "handle": handle,
                "author": {"name": "Volas Editorial Team"},
                "body": composed["article"]["body"],
                "tags": tags[:10],
                "isPublished": True,
                "metafields": [
                    {"namespace": "custom", "key": "content_system", "type": "single_line_text_field", "value": "volas-product-guides"},
                    {"namespace": "custom", "key": "related_product_id", "type": "single_line_text_field", "value": product["id"]},
                    {"namespace": "custom", "key": "related_product_handle", "type": "single_line_text_field", "value": product["handle"]},
                    {"namespace": "custom", "key": "article_slot", "type": "number_integer", "value": str(slot)},
                    {"namespace": "custom", "key": "primary_keyword", "type": "single_line_text_field", "value": full["title"]},
                    {"namespace": "custom", "key": "batch_id", "type": "single_line_text_field", "value": "factual-fill"},
                ],
            }
            if composed["article"].get("image"):
                payload["image"] = composed["article"]["image"]
            var = ROOT / "create-vars.json"
            var.write_text(json.dumps({"article": payload}, ensure_ascii=False), encoding="utf-8")
            result = up.payload(up.run_cli(up.QUERIES / "article-create.graphql", ROOT / "create-result.json", var, mutate=True))
            errors = ((result.get("articleCreate") or {}).get("userErrors")) or []
            created = (result.get("articleCreate") or {}).get("article")
            if errors or not created:
                state["failed"].append({"handle": handle, "errors": errors or result})
                print("CREATE FAIL", handle, errors or result, flush=True)
                break
            state["created"].append(created["id"])
            created_ids.add(created["id"])
            handles.add(handle)
            used_slots.add(slot)
            made += 1
            print(f"CREATE OK {handle} words={composed['words']}", flush=True)
            CREATE_PROGRESS.write_text(json.dumps(state), encoding="utf-8")
            slot += 1
            time.sleep(0.4)
    state["missing_products"] = missing_products
    state["products_checked"] = len(products)
    CREATE_PROGRESS.write_text(json.dumps(state), encoding="utf-8")
    return state


def main():
    progress = wait_for_updater()
    articles = json.loads(ARTICLES.read_text(encoding="utf-8"))
    ids = [article["id"] for article in articles]
    images = one_image_pass(ids)
    created = create_missing(articles)
    report = {
        "existing_posts_updated": len(progress.get("updated") or []),
        "existing_update_failures": len(progress.get("failed") or []),
        "image_posts_checked": len(images.get("updated") or []),
        "image_failures": len(images.get("failed") or []),
        "new_posts_created": len(created.get("created") or []),
        "create_failures": len(created.get("failed") or []),
        "products_checked": created.get("products_checked"),
        "products_missing_posts": created.get("missing_products"),
        "failures": len(progress.get("failed") or []) + len(images.get("failed") or []) + len(created.get("failed") or []),
    }
    REPORT.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print("FINAL " + json.dumps(report), flush=True)


if __name__ == "__main__":
    main()
