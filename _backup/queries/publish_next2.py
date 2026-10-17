import json
import os
import subprocess
import time
import urllib.error
import urllib.request
from pathlib import Path

STORE = "11agbq-wz.myshopify.com"
ROOT = Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\queries")
BATCH_DIR = Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\article-repair-20260913\next2")
QUERY = ROOT / "article-create.graphql"
RESULTS = BATCH_DIR / "results"
RESULTS.mkdir(parents=True, exist_ok=True)
REPORT = BATCH_DIR / "NEXT-002-report.json"
PROGRESS = BATCH_DIR / "NEXT-002-progress.json"

ENV = os.environ.copy()
ENV["NODE_OPTIONS"] = "--dns-result-order=ipv4first"
ENV["SHOPIFY_CLI_AGENT_INFO"] = "n:cursor|v:none|p:none|m:cursor-grok-4.6"
ENV["SHOPIFY_CLI_AGENT_IDS"] = "s:none|r:volas-blog-next2|i:none"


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
        data = json.loads(out_file.read_text(encoding="utf-8"))
        data["_cli_returncode"] = proc.returncode
        return data
    return {"cli_returncode": proc.returncode, "stdout": proc.stdout, "stderr": proc.stderr}


def parse_payload(raw: dict) -> dict:
    if "data" in raw and isinstance(raw.get("data"), dict) and "articleCreate" in raw["data"]:
        return raw["data"]
    if "articleCreate" in raw:
        return raw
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


def write_progress(published, failed, skipped, stopped_reason=None):
    REPORT.write_text(json.dumps({
        "batch_id": "NEXT-002",
        "requested": 50,
        "published_count": len(published),
        "failed_count": len(failed),
        "skipped_count": len(skipped),
        "stopped_reason": stopped_reason,
        "published": published,
        "failed": failed,
        "skipped": skipped,
    }, ensure_ascii=False, indent=2), encoding="utf-8")
    PROGRESS.write_text(json.dumps({
        "batch_id": "NEXT-002",
        "published_count": len(published),
        "failed_count": len(failed),
        "stopped_reason": stopped_reason,
        "created_ids": [p.get("id") for p in published],
        "handles": [p.get("handle") for p in published],
        "products": sorted({p.get("product") for p in published}),
    }, ensure_ascii=False, indent=2), encoding="utf-8")


def main():
    existing = {}
    live_path = Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\article-repair-20260913\live-handles.json")
    if live_path.exists():
        for node in json.loads(live_path.read_text(encoding="utf-8")):
            if node.get("handle"):
                existing[node["handle"]] = node

    files = sorted(BATCH_DIR.glob("next2-*.json"))
    published = []
    failed = []
    skipped = []
    stopped_reason = None

    for var_file in files:
        if stopped_reason:
            skipped.append({"file": var_file.name, "reason": stopped_reason})
            continue
        if len(published) >= 50:
            skipped.append({"file": var_file.name, "reason": "already reached 50 successes"})
            continue
        payload = json.loads(var_file.read_text(encoding="utf-8"))
        article_in = payload["article"]
        handle = article_in["handle"]
        title = article_in["title"]
        product = next(m["value"] for m in article_in["metafields"] if m["key"] == "related_product_handle")
        if handle in existing:
            stopped_reason = f"handle already live: {handle}"
            failed.append({"file": var_file.name, "handle": handle, "error": stopped_reason})
            print(f"STOP existing handle {handle}", flush=True)
            write_progress(published, failed, skipped, stopped_reason)
            continue
        out_file = RESULTS / f"{var_file.stem}-result.json"
        print(f"CREATE {var_file.name} {handle}", flush=True)
        raw = run_create(var_file, out_file)
        data = parse_payload(raw)
        create = data.get("articleCreate") if isinstance(data, dict) else None
        if not create:
            stopped_reason = f"missing articleCreate for {handle}"
            failed.append({"file": var_file.name, "handle": handle, "error": stopped_reason, "raw_keys": list(raw)[:12]})
            print("  STOP missing articleCreate", flush=True)
            write_progress(published, failed, skipped, stopped_reason)
            continue
        errors = create.get("userErrors") or []
        art = create.get("article")
        if errors or not art:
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
                stopped_reason = f"userErrors for {handle}: {errors}"
                failed.append({"file": var_file.name, "handle": handle, "userErrors": errors})
                print("  STOP", errors, flush=True)
                write_progress(published, failed, skipped, stopped_reason)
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
            "image_url": (art.get("image") or {}).get("url"),
            "image_alt": (art.get("image") or {}).get("altText"),
            "tags": art.get("tags") or [],
            "tag_count": len(art.get("tags") or []),
            "published": art.get("isPublished"),
            "blog": (art.get("blog") or {}).get("handle"),
        }
        if art.get("isPublished") and rec["blog"] == "product-guides" and rec["tag_count"] == 10 and rec["image"]:
            published.append(rec)
            print(f"  OK {rec['id']} public={rec['public_status']} tags={rec['tag_count']}", flush=True)
            write_progress(published, failed, skipped)
        else:
            stopped_reason = f"verification failed for {handle}"
            failed.append({"file": var_file.name, "handle": handle, "reason": stopped_reason, "rec": rec})
            print("  STOP verification", rec, flush=True)
            write_progress(published, failed, skipped, stopped_reason)
        time.sleep(0.2)

    write_progress(published, failed, skipped, stopped_reason)
    print("REPORT", REPORT)
    print("published", len(published), "failed", len(failed), "skipped", len(skipped))


if __name__ == "__main__":
    main()
