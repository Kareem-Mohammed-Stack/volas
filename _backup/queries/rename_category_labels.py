import json
import subprocess
import time
from pathlib import Path

STORE = "11agbq-wz.myshopify.com"
QUERIES = Path(__file__).resolve().parent
OUT = QUERIES / "rename-category-labels"
OUT.mkdir(parents=True, exist_ok=True)
SHOPIFY = r"C:\Users\zezos\AppData\Roaming\npm\shopify.cmd"
PROGRESS = OUT / "progress.json"

REPLACEMENTS = (
    ("Electrics", "Electronics"),
    ("Nutritionals", "Nutritions"),
)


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
    if out_file.exists():
        out_file.unlink()
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if out_file.exists() and out_file.stat().st_size > 2:
        return json.loads(out_file.read_text(encoding="utf-8"))
    return {"error": proc.stderr or proc.stdout, "returncode": proc.returncode}


def payload(raw: dict) -> dict:
    if isinstance(raw, dict) and "data" in raw and isinstance(raw["data"], dict):
        return raw["data"]
    return raw if isinstance(raw, dict) else {}


def fetch_blogs() -> list[dict]:
    q = OUT / "blogs.graphql"
    q.write_text("query { blogs(first: 20) { nodes { id handle } } }", encoding="utf-8")
    data = payload(run_cli(q, OUT / "blogs.json"))
    return data.get("blogs", {}).get("nodes", [])


def fetch_articles() -> list[dict]:
    q = OUT / "articles.graphql"
    q.write_text(
        """query Articles($id: ID!, $cursor: String) {
  blog(id: $id) {
    handle
    articles(first: 50, after: $cursor) {
      pageInfo { hasNextPage endCursor }
      nodes {
        id
        handle
        title
        tags
        body
      }
    }
  }
}""",
        encoding="utf-8",
    )
    articles = []
    for blog in fetch_blogs():
        cursor = None
        while True:
            var = OUT / "articles-vars.json"
            var.write_text(json.dumps({"id": blog["id"], "cursor": cursor}), encoding="utf-8")
            data = payload(run_cli(q, OUT / "articles-page.json", var))
            blog_data = data.get("blog") or {}
            page = blog_data.get("articles") or {}
            for node in page.get("nodes") or []:
                node["blog"] = blog_data.get("handle") or blog["handle"]
                articles.append(node)
            page_info = page.get("pageInfo") or {}
            if not page_info.get("hasNextPage"):
                break
            cursor = page_info.get("endCursor")
    return articles


def apply_replacements(text: str) -> str:
    out = text
    for old, new in REPLACEMENTS:
        out = out.replace(old, new)
    return out


def needs_update(article: dict) -> bool:
    haystacks = [article.get("title") or "", article.get("body") or ""]
    haystacks.extend(article.get("tags") or [])
    joined = "\n".join(haystacks)
    return any(old in joined for old, _ in REPLACEMENTS)


def build_update(article: dict) -> dict:
    update = {}
    body = article.get("body") or ""
    new_body = apply_replacements(body)
    if new_body != body:
        update["body"] = new_body
    tags = article.get("tags") or []
    new_tags = [apply_replacements(tag) for tag in tags]
    if new_tags != tags:
        update["tags"] = new_tags
    title = article.get("title") or ""
    new_title = apply_replacements(title)
    if new_title != title:
        update["title"] = new_title
    return update


def update_article(article_id: str, article_input: dict) -> dict:
    var = OUT / "update-vars.json"
    var.write_text(json.dumps({"id": article_id, "article": article_input}, ensure_ascii=False), encoding="utf-8")
    return payload(run_cli(QUERIES / "article-update.graphql", OUT / "update-result.json", var, mutate=True))


def main():
    progress = {"updated": [], "skipped": [], "failed": []}
    if PROGRESS.exists():
        progress = json.loads(PROGRESS.read_text(encoding="utf-8"))
    done = set(progress.get("updated") or [])

    articles = fetch_articles()
    (OUT / "all-articles.json").write_text(json.dumps(articles, ensure_ascii=False), encoding="utf-8")
    print(f"Fetched {len(articles)} articles", flush=True)

    for article in articles:
        if article["id"] in done:
            continue
        if not needs_update(article):
            progress["skipped"].append(article["id"])
            continue
        article_input = build_update(article)
        if not article_input:
            progress["skipped"].append(article["id"])
            continue
        result = update_article(article["id"], article_input)
        errors = ((result.get("articleUpdate") or {}).get("userErrors")) or []
        if errors or "articleUpdate" not in result:
            progress["failed"].append({"id": article["id"], "handle": article["handle"], "errors": errors or result})
            print("FAIL", article["handle"], errors or result, flush=True)
        else:
            progress["updated"].append(article["id"])
            print("OK", article["handle"], flush=True)
        PROGRESS.write_text(json.dumps(progress, ensure_ascii=False, indent=2), encoding="utf-8")
        time.sleep(0.35)

    print(
        json.dumps(
            {
                "updated": len(progress["updated"]),
                "skipped": len(progress["skipped"]),
                "failed": len(progress["failed"]),
            }
        ),
        flush=True,
    )


if __name__ == "__main__":
    main()
