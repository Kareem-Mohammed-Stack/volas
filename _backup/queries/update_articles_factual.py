import html
import json
import os
import re
import subprocess
import time
from pathlib import Path

STORE = "11agbq-wz.myshopify.com"
ROOT = Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\article-repair-20260913\factual-update")
QUERIES = Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\queries")
ROOT.mkdir(parents=True, exist_ok=True)
PRODUCT_CACHE = ROOT / "products.json"
ARTICLE_CACHE = ROOT / "articles.json"
PROGRESS = ROOT / "progress.json"
SHOPIFY = r"C:\Users\zezos\AppData\Roaming\npm\shopify.cmd"

ENV = os.environ.copy()
ENV["NODE_OPTIONS"] = "--dns-result-order=ipv4first"
ENV["SHOPIFY_CLI_AGENT_INFO"] = "n:cursor|v:none|p:none|m:cursor-grok-4.6"
ENV["SHOPIFY_CLI_AGENT_IDS"] = "s:none|r:volas-factual-articles|i:none"


def run_cli(query_file: Path, out_file: Path, var_file: Path | None = None, mutate: bool = False) -> dict:
    cmd = [
        SHOPIFY, "store", "execute",
        "--store", STORE,
        "--version", "2026-07",
        "--json",
        "--query-file", str(query_file),
        "--output-file", str(out_file),
    ]
    if mutate:
        cmd.append("--allow-mutations")
    if var_file:
        cmd.extend(["--variable-file", str(var_file)])
    last = {}
    for attempt in range(1, 4):
        if out_file.exists():
            out_file.unlink()
        proc = subprocess.run(cmd, env=ENV, capture_output=True, text=True)
        if out_file.exists() and out_file.stat().st_size > 2:
            data = json.loads(out_file.read_text(encoding="utf-8"))
            data["_cli_returncode"] = proc.returncode
            return data
        last = {"cli_returncode": proc.returncode, "stdout": (proc.stdout or "")[:500], "stderr": (proc.stderr or "")[:500]}
        time.sleep(2 * attempt)
    return last


def write_query(name: str, text: str) -> Path:
    path = ROOT / name
    path.write_text(text, encoding="utf-8")
    return path


def payload(raw: dict) -> dict:
    if not isinstance(raw, dict):
        return {}
    if "data" in raw and isinstance(raw["data"], dict):
        return raw["data"]
    return raw


def fetch_blogs() -> list[dict]:
    q = write_query("blogs.graphql", "query { blogs(first: 10) { nodes { id handle } } }")
    data = payload(run_cli(q, ROOT / "blogs.json"))
    return data.get("blogs", {}).get("nodes", [])


def fetch_articles() -> list[dict]:
    if ARTICLE_CACHE.exists():
        return json.loads(ARTICLE_CACHE.read_text(encoding="utf-8"))
    q = write_query(
        "articles.graphql",
        """query Articles($id: ID!, $cursor: String) {
  blog(id: $id) {
    handle
    articles(first: 50, after: $cursor) {
      pageInfo { hasNextPage endCursor }
      nodes {
        id
        title
        handle
        tags
        metafields(first: 20) {
          nodes { namespace key value }
        }
      }
    }
  }
}""",
    )
    articles = []
    for blog in fetch_blogs():
        cursor = None
        while True:
            var = ROOT / "articles-vars.json"
            var.write_text(json.dumps({"id": blog["id"], "cursor": cursor}), encoding="utf-8")
            data = payload(run_cli(q, ROOT / "articles-page.json", var))
            block = (data.get("blog") or {}).get("articles") or {}
            for node in block.get("nodes") or []:
                meta = {m["key"]: m["value"] for m in (node.get("metafields") or {}).get("nodes") or [] if m.get("namespace") == "custom"}
                articles.append({
                    "id": node["id"],
                    "title": node["title"],
                    "handle": node["handle"],
                    "tags": node.get("tags") or [],
                    "blog": blog["handle"],
                    "product_id": meta.get("related_product_id"),
                    "product_handle": meta.get("related_product_handle"),
                    "slot": int(meta.get("article_slot") or 0),
                    "keyword": meta.get("primary_keyword") or "",
                })
            page = block.get("pageInfo") or {}
            if not page.get("hasNextPage"):
                break
            cursor = page.get("endCursor")
            time.sleep(0.3)
    ARTICLE_CACHE.write_text(json.dumps(articles, ensure_ascii=False), encoding="utf-8")
    return articles


def fetch_product(product_id: str, cache: dict) -> dict | None:
    if product_id in cache:
        return cache[product_id]
    var = ROOT / "product-vars.json"
    var.write_text(json.dumps({"id": product_id}), encoding="utf-8")
    data = payload(run_cli(QUERIES / "product-facts.graphql", ROOT / "product.json", var))
    product = data.get("product")
    cache[product_id] = product
    PRODUCT_CACHE.write_text(json.dumps(cache, ensure_ascii=False), encoding="utf-8")
    time.sleep(0.2)
    return product


def clean_text(value: str) -> str:
    value = re.sub(r"<br\s*/?>", "\n", value, flags=re.I)
    value = re.sub(r"</p>|</li>|</h[1-6]>", "\n", value, flags=re.I)
    value = re.sub(r"<[^>]+>", " ", value)
    value = html.unescape(value)
    value = re.sub(r"\s+", " ", value).strip()
    return value


def listing_blocks(product: dict) -> list[dict]:
    raw = product.get("descriptionHtml") or ""
    blocks = []
    if raw:
        for match in re.finditer(r"<(h[1-6]|p|li)[^>]*>(.*?)</\1>", raw, flags=re.I | re.S):
            kind = match.group(1).lower()
            text = clean_text(match.group(2))
            if len(text) < 2:
                continue
            blocks.append({"kind": "heading" if kind.startswith("h") else ("item" if kind == "li" else "p"), "text": text})
    if blocks:
        return blocks
    plain = clean_text(product.get("description") or "")
    parts = [part.strip() for part in re.split(r"\n+", plain) if part.strip()]
    if not parts and plain:
        parts = [plain]
    return [{"kind": "p", "text": part} for part in parts if len(part) > 1]


def images_of(product: dict) -> list[dict]:
    seen = set()
    images = []
    for node in (product.get("media") or {}).get("nodes") or []:
        image = (node or {}).get("image") or {}
        url = image.get("url")
        if not url or url in seen:
            continue
        seen.add(url)
        images.append({"url": url, "alt": image.get("altText") or product.get("title") or "Product photo"})
    specific = [image for image in images if "chatgpt" not in image["url"].lower()]
    return specific or images


def words(text: str) -> int:
    return len(re.findall(r"\b[\w']+\b", text))


def render_blocks(blocks: list[dict]) -> str:
    html_parts = []
    items = []

    def flush_items():
        nonlocal items
        if items:
            html_parts.append("<ul>" + "".join(f"<li>{html.escape(item)}</li>" for item in items) + "</ul>")
            items = []

    for block in blocks:
        if block["kind"] == "item":
            items.append(block["text"])
            continue
        flush_items()
        if block["kind"] == "heading":
            html_parts.append(f"<h2>{html.escape(block['text'])}</h2>")
        else:
            html_parts.append(f"<p>{html.escape(block['text'])}</p>")
    flush_items()
    return "\n".join(html_parts)


def compose(product: dict, article: dict) -> dict:
    blocks = listing_blocks(product)
    paragraphs = [block for block in blocks if block["kind"] == "p"]
    headings = [block for block in blocks if block["kind"] == "heading"]
    items = [block for block in blocks if block["kind"] == "item"]
    images = images_of(product)
    slot = article["slot"]
    title = product.get("title") or article["title"]
    options = product.get("options") or []
    variants = (product.get("variants") or {}).get("nodes") or []

    chosen = []
    if paragraphs:
        start = slot % len(paragraphs)
        take = min(len(paragraphs), 4 if len(paragraphs) > 4 else len(paragraphs))
        if len(paragraphs) <= 3:
            take = 2 if len(paragraphs) > 1 else 1
            if slot == 0:
                take = len(paragraphs)
        for index in range(take):
            chosen.append(paragraphs[(start + index) % len(paragraphs)])
    if headings and slot % 2 == 0:
        heading = headings[slot % len(headings)]
        if heading not in chosen:
            chosen.insert(0, heading)
    if items and slot % 3 == 2:
        chosen.extend(items[:12])

    option_bits = []
    for option in options:
        values = [value for value in option.get("values") or [] if value and value != "Default Title"]
        if values:
            option_bits.append(f"{option.get('name')}: {', '.join(values)}")
    variant_names = []
    for variant in variants:
        name = variant.get("title") or ""
        if name and name != "Default Title":
            variant_names.append(name)
    variant_names = list(dict.fromkeys(variant_names))

    sections = []
    if slot % 3 == 1 and option_bits:
        sections.append({"kind": "heading", "text": "Options listed for this product"})
        sections.extend({"kind": "item", "text": bit} for bit in option_bits)
    sections.extend(chosen)
    if slot % 3 != 1 and option_bits:
        sections.append({"kind": "heading", "text": "Options on the product page"})
        sections.extend({"kind": "item", "text": bit} for bit in option_bits)
    if variant_names and (slot % 2 == 1 or not paragraphs):
        shown = variant_names[:20]
        sections.append({"kind": "heading", "text": "Variants"})
        sections.extend({"kind": "item", "text": name} for name in shown)
        if len(variant_names) > len(shown):
            sections.append({"kind": "p", "text": f"The listing includes {len(variant_names)} variants. The product page shows the full list."})

    handle = product.get("handle")
    if handle:
        sections.append({"kind": "p", "text": f"See {title} on the product page for the current options and photos."})

    body = render_blocks(sections)
    if handle:
        body += f'\n<p><a href="/products/{html.escape(handle)}">{html.escape(title)}</a></p>'

    image = images[slot % len(images)] if images else None
    if image:
        alt = html.escape(image["alt"])
        body = f'<p><img src="{html.escape(image["url"])}" alt="{alt}"></p>\n' + body
    update = {"body": body}
    if image:
        update["image"] = {"url": image["url"], "altText": image["alt"][:120]}
    return {"article": update, "words": words(body), "images": len(images)}


def update_article(article: dict, article_input: dict) -> dict:
    var = ROOT / "update-vars.json"
    var.write_text(json.dumps({"id": article["id"], "article": article_input}, ensure_ascii=False), encoding="utf-8")
    return payload(run_cli(QUERIES / "article-update.graphql", ROOT / "update-result.json", var, mutate=True))


def main():
    import sys
    limit = None
    if "--limit" in sys.argv:
        limit = int(sys.argv[sys.argv.index("--limit") + 1])
    progress = {"updated": [], "skipped": [], "failed": []}
    if PROGRESS.exists():
        progress = json.loads(PROGRESS.read_text(encoding="utf-8"))
    done = set(progress.get("updated") or [])
    articles = fetch_articles()
    cache = {}
    if PRODUCT_CACHE.exists():
        cache = json.loads(PRODUCT_CACHE.read_text(encoding="utf-8"))
    count = 0
    for article in articles:
        if article["id"] in done:
            continue
        if limit is not None and count >= limit:
            break
        if not article.get("product_id"):
            progress["skipped"].append({"id": article["id"], "reason": "no related product"})
            continue
        product = fetch_product(article["product_id"], cache)
        if not product:
            progress["failed"].append({"id": article["id"], "reason": "product missing"})
            PROGRESS.write_text(json.dumps(progress, ensure_ascii=False, indent=2), encoding="utf-8")
            continue
        composed = compose(product, article)
        result = update_article(article, composed["article"])
        errors = ((result.get("articleUpdate") or {}).get("userErrors")) or []
        if errors or "articleUpdate" not in result:
            progress["failed"].append({"id": article["id"], "handle": article["handle"], "errors": errors or result})
            print("FAIL", article["handle"], errors or result, flush=True)
        else:
            progress["updated"].append(article["id"])
            print(f"OK {article['handle']} words={composed['words']} images={composed['images']}", flush=True)
            count += 1
        PROGRESS.write_text(json.dumps(progress, ensure_ascii=False, indent=2), encoding="utf-8")
        time.sleep(0.4)
    print(json.dumps({"updated": len(progress["updated"]), "skipped": len(progress["skipped"]), "failed": len(progress["failed"])}), flush=True)


if __name__ == "__main__":
    main()
