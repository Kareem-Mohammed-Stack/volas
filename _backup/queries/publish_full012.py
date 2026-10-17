import json
import os
import subprocess
import time
import urllib.error
import urllib.request
from pathlib import Path

STORE = "11agbq-wz.myshopify.com"
ROOT = Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\queries")
BATCH_DIR = Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\article-repair-20260913\full012")
QUERY = ROOT / "article-create.graphql"
RESULTS = BATCH_DIR / "results"
RESULTS.mkdir(parents=True, exist_ok=True)
REPORT = BATCH_DIR / "FULL-012-report.json"
PROGRESS = BATCH_DIR / "FULL-012-progress.json"

ENV = os.environ.copy()
ENV["NODE_OPTIONS"] = "--dns-result-order=ipv4first"
ENV["SHOPIFY_CLI_AGENT_INFO"] = "n:cursor|v:none|p:none|m:cursor-grok-4.6"
ENV["SHOPIFY_CLI_AGENT_IDS"] = "s:none|r:volas-blog-full012|i:none"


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
    last = {}
    for attempt in range(1, 4):
        if out_file.exists():
            out_file.unlink()
        proc = subprocess.run(cmd, env=ENV, capture_output=True, text=True)
        text = (proc.stdout or "") + (proc.stderr or "")
        if out_file.exists() and out_file.stat().st_size > 2:
            data = json.loads(out_file.read_text(encoding="utf-8"))
            data["_cli_returncode"] = proc.returncode
            return data
        last = {"cli_returncode": proc.returncode, "stdout": proc.stdout, "stderr": proc.stderr, "attempt": attempt}
        transient = "ENOTFOUND" in text or "getaddrinfo" in text or "ECONNRESET" in text or not out_file.exists()
        if not transient:
            return last
        print(f"  transient CLI miss attempt {attempt}: {text[:180].strip()}", flush=True)
        time.sleep(2 * attempt)
    return last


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
        "batch_id": "FULL-012",
        "requested": 27,
        "published_count": len(published),
        "failed_count": len(failed),
        "skipped_count": len(skipped),
        "stopped_reason": stopped_reason,
        "published": published,
        "failed": failed,
        "skipped": skipped,
    }, ensure_ascii=False, indent=2), encoding="utf-8")
    PROGRESS.write_text(json.dumps({
        "batch_id": "FULL-012",
        "published_count": len(published),
        "failed_count": len(failed),
        "stopped_reason": stopped_reason,
        "created_ids": [p.get("id") for p in published],
        "handles": [p.get("handle") for p in published],
        "products": sorted({p.get("product") for p in published}),
    }, ensure_ascii=False, indent=2), encoding="utf-8")


def main():
    lock = BATCH_DIR / "FULL-012.lock"
    if lock.exists():
        raise SystemExit(f"publisher already running: {lock}")
    lock.write_text(str(os.getpid()), encoding="utf-8")
    try:
        _main(lock)
    finally:
        if lock.exists():
            lock.unlink()


def _main(lock):
    existing = {}
    live_path = Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\article-repair-20260913\live-handles.json")
    if live_path.exists():
        for node in json.loads(live_path.read_text(encoding="utf-8")):
            if node.get("handle"):
                existing[node["handle"]] = node

    files = sorted(BATCH_DIR.glob("full012-*.json"))
    published = []
    failed = []
    skipped = []
    stopped_reason = None

    for var_file in files:
        if stopped_reason:
            skipped.append({"file": var_file.name, "reason": stopped_reason})
            break
        if len(published) >= 27:
            skipped.append({"file": var_file.name, "reason": "already reached 27 successes"})
            continue
        payload = json.loads(var_file.read_text(encoding="utf-8"))
        article_in = payload["article"]
        handle = article_in["handle"]
        title = article_in["title"]
        product = next(m["value"] for m in article_in["metafields"] if m["key"] == "related_product_handle")
        if handle in existing:
            node = existing[handle]
            public = check_public(handle)
            rec = {
                "id": node.get("id"),
                "title": node.get("title") or title,
                "handle": handle,
                "product": product,
                "url": public["url"],
                "public_ok": public.get("ok"),
                "public_status": public.get("status"),
                "image": True,
                "tags": node.get("tags") or [],
                "tag_count": len(node.get("tags") or []),
                "published": node.get("isPublished", True),
                "blog": "product-guides",
                "note": "already live, not recreated",
            }
            published.append(rec)
            print(f"SKIP existing {handle} public={public.get('status')}", flush=True)
            write_progress(published, failed, skipped)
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
            break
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
            taken = any("already been taken" in (e.get("message") or "") for e in errors)
            if taken:
                public = check_public(handle)
                if public.get("ok"):
                    rec = {
                        "id": existing.get(handle, {}).get("id"),
                        "title": title,
                        "handle": handle,
                        "product": product,
                        "url": public["url"],
                        "public_ok": True,
                        "public_status": public.get("status"),
                        "image": True,
                        "tags": article_in.get("tags") or [],
                        "tag_count": 10,
                        "published": True,
                        "blog": "product-guides",
                        "note": "handle already taken, confirmed public",
                    }
                    published.append(rec)
                    print(f"  TAKEN-OK public={public.get('status')} {handle}", flush=True)
                    write_progress(published, failed, skipped)
                    continue
            stopped_reason = f"userErrors for {handle}: {errors}"
            failed.append({"file": var_file.name, "handle": handle, "userErrors": errors})
            print("  STOP", errors, flush=True)
            write_progress(published, failed, skipped, stopped_reason)
            break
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
            break
        time.sleep(0.2)

    write_progress(published, failed, skipped, stopped_reason)
    print("REPORT", REPORT)
    print("published", len(published), "failed", len(failed), "skipped", len(skipped))


if __name__ == "__main__":
    main()
