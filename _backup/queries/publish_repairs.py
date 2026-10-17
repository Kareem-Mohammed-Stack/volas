import json
import os
import subprocess
import time
import urllib.error
import urllib.request
from pathlib import Path

STORE = "11agbq-wz.myshopify.com"
ROOT = Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\queries")
UPDATES = Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\article-repair-20260913\updates")
RESULTS = UPDATES / "results"
RESULTS.mkdir(parents=True, exist_ok=True)
QUERY = ROOT / "article-update.graphql"
REPORT = Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\article-repair-20260913\repair-run.json")
SHOPIFY = r"C:\Users\zezos\AppData\Roaming\npm\shopify.cmd"

ENV = os.environ.copy()
ENV["NODE_OPTIONS"] = "--dns-result-order=ipv4first"
ENV["SHOPIFY_CLI_AGENT_INFO"] = "n:cursor|v:none|p:none|m:cursor-grok-4.6"
ENV["SHOPIFY_CLI_AGENT_IDS"] = "s:none|r:volas-blog-repair|i:none"


def run_update(var_file: Path, out_file: Path) -> dict:
    cmd = [
        SHOPIFY, "store", "execute",
        "--store", STORE,
        "--version", "2026-07",
        "--json",
        "--allow-mutations",
        "--query-file", str(QUERY),
        "--variable-file", str(var_file),
        "--output-file", str(out_file),
    ]
    subprocess.run(cmd, env=ENV, capture_output=True, text=True)
    if out_file.exists():
        return json.loads(out_file.read_text(encoding="utf-8"))
    return {}


def parse(raw: dict) -> dict:
    if "articleUpdate" in raw:
        return raw
    data = raw.get("data")
    if isinstance(data, dict) and "articleUpdate" in data:
        return data
    return raw


def check_public(handle: str) -> dict:
    url = f"https://www.volas.net/blogs/product-guides/{handle}"
    req = urllib.request.Request(url, headers={"User-Agent": "VolasBlogRepair/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return {"url": url, "status": resp.status, "ok": 200 <= resp.status < 400}
    except urllib.error.HTTPError as e:
        return {"url": url, "status": e.code, "ok": False}
    except Exception as e:
        return {"url": url, "status": None, "ok": False, "error": str(e)}


def main():
    files = sorted(UPDATES.glob("update-*.json"))
    updated = []
    failed = []
    for var_file in files:
        payload = json.loads(var_file.read_text(encoding="utf-8"))
        handle = payload["article"]["handle"]
        out_file = RESULTS / f"{var_file.stem}-result.json"
        print(f"UPDATE {var_file.name} {handle}", flush=True)
        raw = run_update(var_file, out_file)
        data = parse(raw).get("articleUpdate") or {}
        errors = data.get("userErrors") or []
        art = data.get("article")
        if errors or not art:
            failed.append({"file": var_file.name, "handle": handle, "userErrors": errors, "keys": list(raw)[:8]})
            print("  FAIL", errors or list(raw)[:8], flush=True)
            REPORT.write_text(json.dumps({"updated": updated, "failed": failed}, ensure_ascii=False, indent=2), encoding="utf-8")
            raise SystemExit(f"Stopped on {var_file.name}")
        public = check_public(art.get("handle") or handle)
        rec = {
            "id": art.get("id"),
            "title": art.get("title"),
            "handle": art.get("handle"),
            "published": art.get("isPublished"),
            "tags": len(art.get("tags") or []),
            "image": bool(art.get("image")),
            "blog": (art.get("blog") or {}).get("handle"),
            "public_ok": public.get("ok"),
            "public_status": public.get("status"),
            "url": public["url"],
        }
        if not (art.get("isPublished") and rec["blog"] == "product-guides" and rec["tags"] == 10):
            failed.append({"file": var_file.name, "rec": rec})
            print("  FAIL verify", rec, flush=True)
            REPORT.write_text(json.dumps({"updated": updated, "failed": failed}, ensure_ascii=False, indent=2), encoding="utf-8")
            raise SystemExit(f"Verify failed on {var_file.name}")
        updated.append(rec)
        print(f"  OK {rec['id']} public={rec['public_status']} tags={rec['tags']}", flush=True)
        REPORT.write_text(json.dumps({"updated": updated, "failed": failed}, ensure_ascii=False, indent=2), encoding="utf-8")
        time.sleep(0.15)
    print("DONE", len(updated), "failed", len(failed))


if __name__ == "__main__":
    main()
