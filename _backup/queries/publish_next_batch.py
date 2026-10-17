import json
import os
import subprocess
import time
import urllib.error
import urllib.request
from pathlib import Path

STORE = "11agbq-wz.myshopify.com"
ROOT = Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\queries")
BATCH_DIR = ROOT / "next-batch"
QUERY = ROOT / "article-create.graphql"
RESULTS = BATCH_DIR / "results"
RESULTS.mkdir(parents=True, exist_ok=True)
REPORT = BATCH_DIR / "NEXT-001-report.json"

ENV = os.environ.copy()
ENV["NODE_OPTIONS"] = "--dns-result-order=ipv4first"
ENV["SHOPIFY_CLI_AGENT_INFO"] = "n:cursor|v:none|p:none|m:cursor-grok-4.6"
ENV["SHOPIFY_CLI_AGENT_IDS"] = "s:none|r:volas-blog-next|i:none"


def run_create(var_file: Path, out_file: Path) -> dict:
    cmd = [
        r"C:\Users\zezos\AppData\Roaming\npm\shopify.cmd", "store", "execute",
        "--store", STORE,
        "--version", "2026-07",
        "--json",
        "--allow-mutations",
        "--query-file", str(QUERY),
        "--variable-file", str(var_file),
        "--output-file", str(out_file),
    ]
    proc = subprocess.run(cmd, env=ENV, capture_output=True, text=True)
    if out_file.exists():
        return json.loads(out_file.read_text(encoding="utf-8"))
    return {"cli_returncode": proc.returncode, "stdout": proc.stdout, "stderr": proc.stderr}


def parse_payload(raw: dict) -> dict:
    if "data" in raw and isinstance(raw.get("data"), dict) and "articleCreate" in raw["data"]:
        return raw["data"]
    if "articleCreate" in raw:
        return raw
    # Shopify CLI sometimes wraps
    for key in ("result", "data"):
        val = raw.get(key)
        if isinstance(val, dict) and "articleCreate" in val:
            return val
        if isinstance(val, dict) and "data" in val and "articleCreate" in val["data"]:
            return val["data"]
    return raw


def check_public(handle: str) -> dict:
    url = f"https://www.volas.net/blogs/product-guides/{handle}"
    req = urllib.request.Request(url, method="GET", headers={"User-Agent": "VolasBlogBot/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return {"url": url, "status": resp.status, "ok": 200 <= resp.status < 400}
    except urllib.error.HTTPError as e:
        return {"url": url, "status": e.code, "ok": False}
    except Exception as e:
        return {"url": url, "status": None, "ok": False, "error": str(e)}


def main():
    existing = {}
    progress_path = ROOT / "progress.json"
    if progress_path.exists():
        progress = json.loads(progress_path.read_text(encoding="utf-8"))
        for node in progress.get("blog", {}).get("articles", {}).get("nodes", []):
            if node.get("handle"):
                existing[node["handle"]] = node

    files = sorted(BATCH_DIR.glob("next-*.json"))
    published = []
    failed = []
    skipped = []
    blocked = []

    for var_file in files:
        if len(published) >= 50:
            skipped.append({"file": var_file.name, "reason": "already reached 50 successes"})
            continue
        payload = json.loads(var_file.read_text(encoding="utf-8"))
        article_in = payload["article"]
        handle = article_in["handle"]
        title = article_in["title"]
        product = next(m["value"] for m in article_in["metafields"] if m["key"] == "related_product_handle")
        if handle in existing:
            node = existing[handle]
            public = check_public(handle)
            published.append({
                "id": node.get("id"),
                "title": node.get("title") or title,
                "handle": handle,
                "product": product,
                "url": public["url"],
                "public_ok": public.get("ok"),
                "public_status": public.get("status"),
                "image": bool(node.get("image")),
                "tags": len(node.get("tags") or []),
                "published": node.get("isPublished"),
                "blog": "product-guides",
                "note": "already live, not recreated",
            })
            print(f"SKIP existing {handle} public={public.get('status')}", flush=True)
            continue
        out_file = RESULTS / f"{var_file.stem}-result.json"
        print(f"CREATE {var_file.name} {handle}", flush=True)
        raw = run_create(var_file, out_file)
        data = parse_payload(raw)
        create = data.get("articleCreate") if isinstance(data, dict) else None
        if not create:
            failed.append({"file": var_file.name, "handle": handle, "error": "missing articleCreate", "raw_keys": list(raw)[:12]})
            print("  FAIL missing articleCreate", flush=True)
            continue
        errors = create.get("userErrors") or []
        art = create.get("article")
        if errors or not art:
            # retry without metafields once
            retry_file = RESULTS / f"{var_file.stem}-retry.json"
            retry_payload = json.loads(var_file.read_text(encoding="utf-8"))
            retry_payload["article"].pop("metafields", None)
            retry_file.write_text(json.dumps(retry_payload, ensure_ascii=False, indent=2), encoding="utf-8")
            retry_out = RESULTS / f"{var_file.stem}-retry-result.json"
            print("  retry without metafields", flush=True)
            raw = run_create(retry_file, retry_out)
            data = parse_payload(raw)
            create = data.get("articleCreate") if isinstance(data, dict) else None
            errors = (create or {}).get("userErrors") or []
            art = (create or {}).get("article")
            if errors or not art:
                failed.append({"file": var_file.name, "handle": handle, "userErrors": errors})
                print("  FAIL", errors, flush=True)
                continue
        public = check_public(art.get("handle") or handle)
        rec = {
            "id": art.get("id"),
            "title": art.get("title") or title,
            "handle": art.get("handle") or handle,
            "product": product,
            "url": public["url"],
            "public_ok": public.get("ok"),
            "public_status": public.get("status"),
            "image": bool(art.get("image")),
            "tags": len(art.get("tags") or []),
            "published": art.get("isPublished"),
            "blog": (art.get("blog") or {}).get("handle"),
        }
        if art.get("isPublished") and rec["blog"] == "product-guides":
            published.append(rec)
            print(f"  OK {rec['id']} public={rec['public_status']} tags={rec['tags']}", flush=True)
        else:
            failed.append({"file": var_file.name, "handle": handle, "reason": "not published on product-guides", "rec": rec})
            print("  FAIL unpublished or wrong blog", rec, flush=True)
        REPORT.write_text(json.dumps({
            "batch_id": "NEXT-001",
            "requested": 50,
            "published_count": len(published),
            "failed_count": len(failed),
            "skipped_count": len(skipped),
            "blocked_count": len(blocked),
            "published": published,
            "failed": failed,
            "skipped": skipped,
            "blocked": blocked,
        }, ensure_ascii=False, indent=2), encoding="utf-8")
        time.sleep(0.2)

    report = {
        "batch_id": "NEXT-001",
        "requested": 50,
        "published_count": len(published),
        "failed_count": len(failed),
        "skipped_count": len(skipped),
        "blocked_count": len(blocked),
        "published": published,
        "failed": failed,
        "skipped": skipped,
        "blocked": blocked,
    }
    REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print("REPORT", REPORT)
    print("published", len(published), "failed", len(failed), "skipped", len(skipped), "blocked", len(blocked))


if __name__ == "__main__":
    main()
