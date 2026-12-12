"""Converts the part-family frames (families.py) to WebP. Optional: source folder, target folder."""
SHADOW = 0.42
import os, sys
import numpy as np
from PIL import Image
import polish

HERE = os.path.dirname(os.path.abspath(__file__))
SRCS = [os.path.join(HERE, d) for d in ("renders", "renders_light")]
DST = os.path.join(HERE, "..", "website-v2", "public", "sequences")
FORCE_LIGHT = "--force-light" in sys.argv


def clean_shadow(img):
    """Keep the object untouched; fade the shadow-only pixels so the veil disappears."""
    a = np.asarray(img.convert("RGBA")).astype(np.float32) / 255.0
    rgb, alpha = a[..., :3], a[..., 3]
    lum = rgb.max(axis=2)
    # shadow-catcher pixels are near-black with partial alpha; object pixels carry colour
    shadow = (lum < 0.08) & (alpha < 0.995)
    t = np.clip((alpha - 0.075) / 0.925, 0, 1)        # drop the veil (below ~7.5%)
    t = t ** 0.85                                      # keep the soft penumbra
    # fade towards the frame edges so no shadow (or cropped board) ends in a straight line
    h, w = alpha.shape
    yy = np.linspace(0, 1, h)[:, None]; xx = np.linspace(0, 1, w)[None, :]
    edge = np.minimum(np.minimum(yy, 1 - yy) / 0.16, np.minimum(xx, 1 - xx) / 0.12)
    edge = np.clip(edge, 0, 1); edge = edge * edge * (3 - 2 * edge)
    alpha = np.where(shadow, t * SHADOW * edge, alpha)
    soft = np.clip(np.minimum(np.minimum(yy, 1 - yy), np.minimum(xx, 1 - xx)) / 0.03, 0, 1)
    alpha = alpha * soft                               # gentle 3% fade on anything touching the edge
    rgb = np.where(shadow[..., None], 0.035, rgb)      # neutral, faintly green-black shadow tone
    rgb[..., 1] = np.where(shadow, 0.05, rgb[..., 1])
    out = np.dstack([rgb, alpha])
    return Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8), "RGBA")



src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "renders_light")
dst = sys.argv[2] if len(sys.argv) > 2 else DST
for key in sorted(os.listdir(src)):
    if not key.startswith("fam-"): continue
    os.makedirs(os.path.join(dst, key), exist_ok=True)
    for f in sorted(os.listdir(os.path.join(src, key))):
        out = os.path.join(dst, key, f[:-4] + ".webp"); a = os.path.join(src, key, f)
        if f.endswith(".png") and ("--again" in sys.argv or not (os.path.exists(out) and os.path.getmtime(out) >= os.path.getmtime(a))):
            polish.save(clean_shadow(Image.open(a)), out)
