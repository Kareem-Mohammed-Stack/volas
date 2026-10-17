import json
import subprocess
import time
from pathlib import Path

import expand_articles as ex
import update_articles_factual as up

PID = 4416
ROOT = up.ROOT / "expand-new"
ROOT.mkdir(parents=True, exist_ok=True)
CREATED = up.ROOT / "finish" / "created.json"
PROGRESS = ROOT / "progress.json"


def alive(pid: int) -> bool:
    proc = subprocess.run(["tasklist", "/FI", f"PID eq {pid}"], capture_output=True, text=True)
    return str(pid) in (proc.stdout or "")


def fetch_articles(ids: list[str]) -> list[dict]:
    query = up.write_query(
        "created-articles.graphql",
        """query Created($ids: [ID!]!) {
  nodes(ids: $ids) {
    ... on Article {
      id
      handle
      metafields(first: 15) { nodes { namespace key value } }
    }
  }
}""",
    )
    found = []
    for index in range(0, len(ids), 40):
        var = ROOT / "fetch-vars.json"
        var.write_text(json.dumps({"ids": ids[index:index + 40]}), encoding="utf-8")
        data = up.payload(up.run_cli(query, ROOT / "fetch-result.json", var))
        found.extend(node for node in data.get("nodes") or [] if node and node.get("id"))
        time.sleep(0.3)
    return found


def main():
    created = json.loads(CREATED.read_text(encoding="utf-8")).get("created") or []
    state = json.loads(PROGRESS.read_text(encoding="utf-8")) if PROGRESS.exists() else {"updated": [], "failed": []}
    done = set(state["updated"])
    pending = [article_id for article_id in created if article_id not in done]
    print(f"expand new pending={len(pending)}", flush=True)
    cache = json.loads(up.PRODUCT_CACHE.read_text(encoding="utf-8")) if up.PRODUCT_CACHE.exists() else {}
    for node in fetch_articles(pending):
        meta = {item["key"]: item["value"] for item in (node.get("metafields") or {}).get("nodes") or [] if item.get("namespace") == "custom"}
        product_id = meta.get("related_product_id")
        if not product_id:
            state["failed"].append({"id": node["id"], "reason": "no product"})
            continue
        product = up.fetch_product(product_id, cache)
        if not product:
            state["failed"].append({"id": node["id"], "reason": "product missing"})
            continue
        article = {"id": node["id"], "handle": node.get("handle"), "slot": int(meta.get("article_slot") or 0)}
        body = ex.expand_body(product, article)
        var = ROOT / "vars.json"
        var.write_text(json.dumps({"id": node["id"], "article": {"body": body}}, ensure_ascii=False), encoding="utf-8")
        result = up.payload(up.run_cli(up.QUERIES / "article-update.graphql", ROOT / "result.json", var, mutate=True))
        errors = ((result.get("articleUpdate") or {}).get("userErrors")) or []
        if errors or "articleUpdate" not in result:
            state["failed"].append({"id": node["id"], "errors": errors or result})
            print("NEW FAIL", node.get("handle"), flush=True)
        else:
            state["updated"].append(node["id"])
            print(f"NEW OK {node.get('handle')} words={up.words(body)}", flush=True)
        PROGRESS.write_text(json.dumps(state), encoding="utf-8")
        time.sleep(0.35)
    print(json.dumps({"expanded": len(state["updated"]), "failed": len(state["failed"])}), flush=True)


if __name__ == "__main__":
    main()
