"""Trim an extract produced by mine.py to a compact per-change record.
usage: python -I -B trim.py <in> <out>
"""
import sys

src, dst = sys.argv[1], sys.argv[2]
keep = {"Route:": 90, "主线:": 90, "- Outcome:": 200, "- Gate:": 110, "Why:": 170}
out = []
for blk in open(src, encoding="utf-8").read().split("\n\n"):
    lines = blk.split("\n")
    rec = [lines[0]]
    for l in lines[1:]:
        for k, n in keep.items():
            if l.startswith(k):
                rec.append(l[: len(k) + 1 + n])
    out.append("\n".join(rec))
open(dst, "w", encoding="utf-8").write("\n\n".join(out))
print(dst, len(out), "records", len("\n\n".join(out).encode("utf-8")), "bytes")
