"""One-off: softens the outer edge of the floor shadow in the frames already on the site (new frames get it from polish.py)."""
import glob, os, sys, time
from multiprocessing import Pool
import numpy as np
from PIL import Image
from polish import feather
HERE = os.path.dirname(os.path.abspath(__file__))
KEYS = ["battery", "heavy", "returnable", "design", "expendable", "ckd", "onsite"] + ["fam-" + k for k in ("torque", "door", "engine", "body", "axle", "bike")]

def one(f):
    a = feather(np.asarray(Image.open(f).convert("RGBA")).copy())
    Image.fromarray(a).save(f + ".tmp", "WEBP", quality=80, alpha_quality=100, method=4)
    for i in range(40):                                            # the dev server may be reading the old file for a moment
        try: os.replace(f + ".tmp", f); break
        except PermissionError: time.sleep(.25)
    else: return -1
    return os.path.getsize(f)

if __name__ == "__main__":
    fs = [f for k in KEYS for f in sorted(glob.glob(os.path.join(HERE, "..", "website-v2", "public", "sequences", k + "-light", "f_*.webp")))]
    since = float(sys.argv[1]) if len(sys.argv) > 1 else 1e12      # frames newer than this were done already: never soften twice
    fs = [f for f in fs if os.path.getmtime(f) < since]
    with Pool(4) as p: s = p.map(one, fs, 8)
    print(len(fs), "frames,", sum(s) // 1024, "KB, still locked:", s.count(-1))
