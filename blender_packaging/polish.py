"""Smooths the render grain in see-through board and in the floor shadow, without touching solid parts or edges.
The grain was most of every file: removing it makes the frames about four times smaller and the walls cleaner."""
import cv2
import numpy as np
from PIL import Image


def polish(img):
    a = np.asarray(img.convert("RGBA")).astype(np.float32) / 255
    rgb, al = a[..., :3].copy(), a[..., 3].copy()
    soft = ((al > .015) & (al < .97)).astype(np.float32)          # only where you can see through
    if soft.mean() < .002:
        return img
    m = cv2.GaussianBlur(soft, (0, 0), 1.2) * soft
    s = al
    for _ in range(3):
        s = cv2.bilateralFilter(s, 9, .09, 4)
    al2 = al * (1 - m) + s * m
    pre = rgb * al[..., None]                                      # colour is filtered premultiplied, so edges do not bleed
    q = pre
    for _ in range(2):
        q = cv2.bilateralFilter(q, 7, .05, 3)
    col = np.where(s[..., None] > .02, q / np.maximum(s[..., None], .02), rgb)
    rgb2 = rgb * (1 - m[..., None]) + np.clip(col, 0, 1) * m[..., None]
    al2[al2 < .012] = 0
    rgb2[al2 == 0] = 0
    return Image.fromarray((np.dstack([rgb2, al2]).clip(0, 1) * 255 + .5).astype(np.uint8), "RGBA")


def feather(a):
    """lets the floor shadow fade out to nothing instead of stopping at a visible edge"""
    x = a[..., 3].astype(np.float32) / 255; sh = (a[..., :3].max(2) < 30) & (x < .5); t = np.clip(x / .17, 0, 1)
    a[..., 3] = np.where(sh, x * t * t * (3 - 2 * t) * 255 + .5, a[..., 3]).astype(np.uint8); return a


def save(img, path):
    a = feather(np.asarray(polish(img)).copy()); A = a[..., 3]; k = (A > 0) & (A < 252)
    A[k] = np.clip(np.round(A[k] / 3.0) * 3, 0, 255)               # fewer see-through levels pack smaller; steps this fine do not show
    Image.fromarray(a).save(path, "WEBP", quality=74, alpha_quality=100, method=6)
