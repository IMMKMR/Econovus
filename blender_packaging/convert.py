"""Convert rendered frames to WebP for the website (only converts frames not yet converted).
renders/<key>/*.jpg        -> opaque studio sequences
renders_light/<key>/*.png  -> transparent sequences for the brand-colour sections.
                              The shadow-catcher floor leaves a faint grey veil over the whole
                              frame; it is removed here so only a soft contact shadow remains.
Pass --force-light to re-process every transparent frame.
"""
import os, sys
import numpy as np
from PIL import Image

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
    alpha = np.where(shadow, t * 0.82 * edge, alpha)
    soft = np.clip(np.minimum(np.minimum(yy, 1 - yy), np.minimum(xx, 1 - xx)) / 0.03, 0, 1)
    alpha = alpha * soft                               # gentle 3% fade on anything touching the edge
    rgb = np.where(shadow[..., None], 0.035, rgb)      # neutral, faintly green-black shadow tone
    rgb[..., 1] = np.where(shadow, 0.05, rgb[..., 1])
    out = np.dstack([rgb, alpha])
    return Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8), "RGBA")


n = 0
for src in SRCS:
    if not os.path.isdir(src):
        continue
    light = src.endswith("renders_light")
    for key in sorted(os.listdir(src)):
        d = os.path.join(src, key)
        if not os.path.isdir(d):
            continue
        os.makedirs(os.path.join(DST, key), exist_ok=True)
        for f in sorted(os.listdir(d)):
            if not f.endswith((".jpg", ".png")):
                continue
            out = os.path.join(DST, key, os.path.splitext(f)[0] + ".webp")
            fresh = os.path.exists(out) and os.path.getmtime(out) >= os.path.getmtime(os.path.join(d, f))
            if fresh and not (light and FORCE_LIGHT):
                continue
            try:
                im = Image.open(os.path.join(d, f))
                if light:
                    im = clean_shadow(im)
                im.save(out, "WEBP", quality=82, method=4)
                n += 1
            except Exception as e:
                print("skip", key, f, e)
print("converted", n)
