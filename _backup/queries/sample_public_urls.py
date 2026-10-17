import json
import random
import time
import urllib.error
import urllib.request
from pathlib import Path

OUT = Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\article-repair-20260913")
inv = json.loads((OUT / "FINAL-INVENTORY.json").read_text(encoding="utf-8"))
new = json.loads((OUT / "full012" / "FULL-012-report.json").read_text(encoding="utf-8"))["published"]
live_path = OUT / "live-handles.json"
live = json.loads(live_path.read_text(encoding="utf-8"))
existing = {n["handle"] for n in live}
added = 0
for p in new:
    if p["handle"] not in existing:
        live.append({"id": p.get("id"), "title": p["title"], "handle": p["handle"], "isPublished": True, "tags": p.get("tags") or []})
        existing.add(p["handle"])
        added += 1
live_path.write_text(json.dumps(live, ensure_ascii=False, indent=2), encoding="utf-8")
print("live", len(live), "added", added)

urls = [p["url"] for p in new]
old = [a["public_url"] for a in inv["articles"] if a["article_handle"] not in {p["handle"] for p in new}]
random.seed(14)
sample = random.sample(old, 33)
urls.extend(sample)
print("checking", len(urls), "urls slowly")

def check(url, attempt=1):
    req = urllib.request.Request(url, method="GET", headers={"User-Agent": "VolasBlogBot/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=25) as resp:
            return resp.status, True
    except urllib.error.HTTPError as e:
        if e.code == 429 and attempt < 4:
            wait = 10 * attempt
            print("  429 sleep", wait, url.split("/")[-1], flush=True)
            time.sleep(wait)
            return check(url, attempt + 1)
        return e.code, False
    except Exception as e:
        return str(e), False

ok = 0
fail = []
for i, url in enumerate(urls, 1):
    status, good = check(url)
    if good:
        ok += 1
    else:
        fail.append({"url": url, "status": status})
        print("FAIL", status, url)
    time.sleep(1.1)
    if i % 10 == 0:
        print(f"  {i}/{len(urls)} ok={ok} fail={len(fail)}", flush=True)

Path(OUT / "FINAL-URL-SAMPLE.json").write_text(json.dumps({
    "checked": len(urls),
    "ok": ok,
    "fail": fail,
    "includes_all_new_27": True,
    "includes_random_older": 33,
}, ensure_ascii=False, indent=2), encoding="utf-8")
print("SAMPLE ok", ok, "fail", len(fail))
