from pathlib import Path
src = Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\queries\publish_next11.py").read_text(encoding="utf-8")
dst = src.replace("next11", "full012").replace("NEXT-011", "FULL-012")
dst = dst.replace('"requested": 50', '"requested": 27')
dst = dst.replace("len(published) >= 50", "len(published) >= 27")
dst = dst.replace("already reached 50 successes", "already reached 27 successes")
Path(r"C:\Users\zezos\OneDrive\Desktop\orca\volas\_backup\queries\publish_full012.py").write_text(dst, encoding="utf-8")
print("ok")
