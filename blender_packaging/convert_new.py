"""Puts rendered packs into the site, only complete sets unless --partial.   python convert_new.py <folder> <count> <name> [name ...] [--partial]"""
import os, sys
import cv2
import numpy as np
from PIL import Image
import polish
cv2.setNumThreads(2); HERE = os.path.dirname(os.path.abspath(__file__)); SHADOW = 0.42
src = open(os.path.join(HERE, "convert_families.py"), encoding="utf8").read(); exec("def clean_shadow" + src.split("def clean_shadow", 1)[1].split("\nsrc = ")[0])
DST = os.path.join(HERE, "..", "website-v2", "public", "sequences"); part = "--partial" in sys.argv; folder, count, *names = [a for a in sys.argv[1:] if a != "--partial"]
for n in names:
    d = os.path.join(folder, n); fs = sorted(f for f in os.listdir(d) if f.endswith(".png")) if os.path.isdir(d) else []
    if len(fs) < int(count) and not part: print("not ready:", n, len(fs), "of", count); continue
    out = os.path.join(DST, n); os.makedirs(out, exist_ok=True)
    first = int(fs[0][2:5]) if n.endswith("-night") else 0          # the black part starts at frame 27: number it from 0
    if n.endswith("-night"): first = 27
    for f in fs:
        o, i = os.path.join(out, "f_%03d.webp" % (int(f[2:5]) - first)), os.path.join(d, f)
        if os.path.exists(o) and os.path.getmtime(o) > os.path.getmtime(i) and not part: continue
        polish.save(clean_shadow(Image.open(i)), o + ".tmp"); os.replace(o + ".tmp", o)
    print("done:", n, len(fs), sum(os.path.getsize(os.path.join(out, f)) for f in os.listdir(out)) // 1024, "KB")
