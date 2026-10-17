import json
import time
import urllib.error
import urllib.request
from pathlib import Path

OUT = Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\article-repair-20260913")
final = json.loads((OUT / "FINAL-VERIFICATION.json").read_text(encoding="utf-8"))
fails = final.get("public_url_fail") or []
print("retrying", len(fails), "urls")

ok = final.get("public_url_ok") or 0
still = []


def check(url, attempt=1):
    req = urllib.request.Request(url, method="GET", headers={"User-Agent": "VolasBlogBot/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=25) as resp:
            return resp.status, 200 <= resp.status < 400
    except urllib.error.HTTPError as e:
        if e.code == 429 and attempt < 5:
            wait = min(30, 2 ** attempt)
            print("  429", url.split("/")[-1], "sleep", wait, "attempt", attempt, flush=True)
            time.sleep(wait)
            return check(url, attempt + 1)
        return e.code, False
    except Exception as e:
        if attempt < 4:
            time.sleep(2 * attempt)
            return check(url, attempt + 1)
        return str(e), False


for i, row in enumerate(fails, 1):
    url = row["url"]
    status, good = check(url)
    if good:
        ok += 1
    else:
        still.append({"url": url, "status": status})
    if i % 25 == 0:
        print(f"  {i}/{len(fails)} ok_total={ok} still={len(still)}", flush=True)
    time.sleep(0.12)

final["public_url_ok"] = ok
final["public_url_fail"] = still
(OUT / "FINAL-VERIFICATION.json").write_text(json.dumps(final, ensure_ascii=False, indent=2), encoding="utf-8")
print("DONE public_ok", ok, "fail", len(still))
