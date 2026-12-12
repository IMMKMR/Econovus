"""Converts the solution frames (solutions_hd.py) to WebP and swaps them into the site.
  python convert_solutions.py light | dark"""
import os, sys
import numpy as np
from PIL import Image
import polish
HERE = os.path.dirname(os.path.abspath(__file__))
SHADOW = 0.42
src = open(os.path.join(HERE, "convert_families.py"), encoding="utf8").read()
exec("def clean_shadow" + src.split("def clean_shadow", 1)[1].split("\nsrc = ")[0])
DST = os.path.join(HERE, "..", "website-v2", "public", "sequences")
KEYS = ["battery", "heavy", "returnable", "design", "expendable", "ckd", "onsite"]
light = sys.argv[1] == "light"; N = 48
for k in KEYS:
    name = k + ("-light" if light else ""); d = os.path.join(HERE, "renders_hd", name); ext = ".png" if light else ".jpg"
    have = [f for f in sorted(os.listdir(d)) if f.endswith(ext)] if os.path.isdir(d) else []
    if len(have) < N: print("skipped", name, len(have), "of", N); continue        # never mix old and new frames
    for f in have:
        im = Image.open(os.path.join(d, f)); out = os.path.join(DST, name, f[:-4] + ".webp")
        if light: polish.save(clean_shadow(im), out)
        else: im.convert("RGB").save(out, "WEBP", quality=80, method=6)
    print("converted", name)
