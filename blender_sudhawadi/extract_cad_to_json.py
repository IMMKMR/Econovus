import json
import os

RAW_PATH = r"C:\Users\imman\.gemini\antigravity\brain\84d31073-1bf1-41c9-909a-8925da8a196c\scratch\region_raw.json"
OUT_DIR = r"d:\IK\Econovous\blender_sudhawadi"
os.makedirs(OUT_DIR, exist_ok=True)

OX, OY = -410.457, 1313.506

with open(RAW_PATH) as f:
    raw = json.load(f)

def shift_pts(pts):
    return [[round(p[0] - OX, 3), round(p[1] - OY, 3)] for p in pts]

def shift_bbox(b):
    return [round(b[0] - OX, 3), round(b[1] - OY, 3), round(b[2] - OX, 3), round(b[3] - OY, 3)]

# 1. Deduplicate polygons by (round(w,2), round(h,2), round(cx,1), round(cy,1))
seen_poly = set()
unique_polys = []
for p in raw["polys"]:
    b = p["bbox"]
    cx = (b[0] + b[2]) / 2.0 - OX
    cy = (b[1] + b[3]) / 2.0 - OY
    key = (round(p["w"], 1), round(p["h"], 1), round(cx, 1), round(cy, 1), p["n"])
    if key not in seen_poly:
        seen_poly.add(key)
        unique_polys.append({
            "layer": p["layer"],
            "closed": p["closed"],
            "n": p["n"],
            "w": p["w"],
            "h": p["h"],
            "bbox": shift_bbox(b),
            "pts": shift_pts(p["pts"])
        })

# 2. Identify key site & building polygons
def find_best_poly(w_target, h_target, tol=2.0, n_min=3):
    best = None
    best_err = 1e9
    for p in unique_polys:
        if p["n"] >= n_min:
            err = abs(p["w"] - w_target) + abs(p["h"] - h_target)
            if err < tol and err < best_err:
                best_err = err
                best = p
    return best

site_boundary = find_best_poly(316.13, 183.68, tol=2.0)
sudha_river = find_best_poly(83.99, 216.25, tol=2.0)
entrance_driveway = find_best_poly(87.17, 30.82, tol=2.0)
shed_1 = find_best_poly(136.00, 64.00, tol=1.0)
shed_2 = find_best_poly(136.00, 15.00, tol=1.0)
shed_3 = find_best_poly(135.99, 27.27, tol=1.5)
shed_4 = find_best_poly(72.13, 37.97, tol=2.0) or find_best_poly(78.01, 34.72, tol=2.0)

green_belt_east = find_best_poly(50.43, 92.21, tol=2.0)
open_space_se = find_best_poly(65.79, 29.72, tol=2.0)

# Find Office G+1 & Labour Housing polygons
office_poly = None
labour_poly = None
for p in unique_polys:
    b = p["bbox"]
    # Office G+1 is near (24.7, -62.7) in shifted coords, ~507.6 sq.m
    if 10 < p["w"] < 35 and 10 < p["h"] < 35 and -85 < b[1] < -45 and -5 < b[0] < 45:
        if 400 < p["w"] * p["h"] < 700:
            office_poly = p
    # Labour housing is near (-21, 85) in shifted coords, ~250 sq.m
    if 10 < p["w"] < 30 and 10 < p["h"] < 30 and 70 < b[1] < 110 and -45 < b[0] < 0:
        if 180 < p["w"] * p["h"] < 400:
            labour_poly = p

# 3. Extract Shed 2 paper reels (0.8m <= r <= 1.0m, inside Shed 2 Y in [-16, 1], X in [40, 115])
seen_reels = set()
reels = []
for c in raw["circles"]:
    rx = round(c["x"] - OX, 3)
    ry = round(c["y"] - OY, 3)
    r = c["r"]
    if 0.7 <= r <= 1.1 and 40 <= rx <= 115 and -16 <= ry <= 2:
        k = (round(rx, 2), round(ry, 2))
        if k not in seen_reels:
            seen_reels.add(k)
            reels.append({"x": rx, "y": ry, "r": r})

# 4. Extract interior partition/equipment polylines inside Sheds 1-3 (1.5m <= size <= 60m)
interior_polys = []
for p in unique_polys:
    b = p["bbox"]
    if -5 <= b[0] <= 145 and -60 <= b[1] <= 70:
        if 1.5 <= max(p["w"], p["h"]) <= 60 and min(p["w"], p["h"]) >= 0.3:
            interior_polys.append(p)

# 5. Extract clean text anchors
anchors = []
seen_txt = set()
for t in raw["texts"]:
    tx = round(t["x"] - OX, 2)
    ty = round(t["y"] - OY, 2)
    txt = t["text"].strip()
    if len(txt) > 2 and txt != '1/2"':
        k = (txt, round(tx, 0), round(ty, 0))
        if k not in seen_txt:
            seen_txt.add(k)
            anchors.append({"text": txt, "x": tx, "y": ty, "layer": t["layer"]})

cad_data = {
    "origin_dxf_m": [OX, OY],
    "site_boundary": site_boundary,
    "sudha_river": sudha_river,
    "entrance_driveway": entrance_driveway,
    "green_belt_east": green_belt_east,
    "open_space_se": open_space_se,
    "sheds": {
        "shed_1": shed_1,
        "shed_2": shed_2,
        "shed_3": shed_3,
        "shed_4": shed_4,
        "office_g1": office_poly,
        "labour_housing": labour_poly,
    },
    "shed2_reels": reels,
    "interior_polys": interior_polys,
    "anchors": anchors,
}

out_path = os.path.join(OUT_DIR, "cad_data.json")
with open(out_path, "w") as f:
    json.dump(cad_data, f, indent=2)

print("Wrote", out_path)
print("  site_boundary:", bool(site_boundary))
print("  sudha_river:", bool(sudha_river))
print("  entrance_driveway:", bool(entrance_driveway))
print("  shed_1:", shed_1["w"] if shed_1 else None, "x", shed_1["h"] if shed_1 else None)
print("  shed_2:", shed_2["w"] if shed_2 else None, "x", shed_2["h"] if shed_2 else None)
print("  shed_3:", shed_3["w"] if shed_3 else None, "x", shed_3["h"] if shed_3 else None)
print("  shed_4:", shed_4["w"] if shed_4 else None, "x", shed_4["h"] if shed_4 else None)
print("  office_g1:", office_poly["bbox"] if office_poly else None)
print("  labour_housing:", labour_poly["bbox"] if labour_poly else None)
print("  shed2_reels:", len(reels))
print("  interior_polys:", len(interior_polys))
print("  anchors:", len(anchors))
