"""
Architectural Structure Builder:
- Shed 1 (136 x 64 m | Plinth +1.0, Window +5.0, Eave +12.3, Ridge +15.5)
- Shed 2 (136 x 15 m | Plinth +1.0, Eave +9.5 -> 12.3)
- Shed 3 (2,397 sq.m CAD clipped polygon | Eave +12.5, Ridge +15.5)
- Shed 4 (2,738 sq.m CAD polygon | Eave +12.5, Ridge +15.5)
- Office G+1 (507.6 sq.m | 2 storeys + glass curtain wall + interior rooms)
"""
import math
import bpy
import bmesh
from mesh_utils import (
    get_collection,
    make_box,
    make_cylinder,
    extrude_polygon,
    link_obj,
    assign_mat,
)


def _add_portal_frames(name, x0, x1, y0, y1, z_base, z_eave, z_ridge, bay_step, col, mat_steel):
    """Build structural steel portal columns + pitched roof trusses along X."""
    bm = bmesh.new()
    ymid = (y0 + y1) * 0.5
    length_x = x1 - x0
    n_bays = max(2, int(round(length_x / bay_step)))
    xs = [x0 + i * (length_x / n_bays) for i in range(n_bays + 1)]

    def add_bar(p1, p2, w, h):
        from mathutils import Vector, Matrix
        v1 = Vector(p1)
        v2 = Vector(p2)
        d = v2 - v1
        L = d.length
        if L < 0.05:
            return
        mid = (v1 + v2) * 0.5
        ret = bmesh.ops.create_cube(bm, size=1.0)
        verts = ret["verts"]
        bmesh.ops.scale(bm, vec=(L, w, h), verts=verts)
        rot = d.normalized().to_track_quat("X", "Z").to_matrix()
        bmesh.ops.rotate(bm, verts=verts, cent=(0, 0, 0), matrix=rot)
        bmesh.ops.translate(bm, verts=verts, vec=mid)

    for x in xs:
        # Perimeter columns (west/east edges on south & north walls)
        add_bar((x, y0 + 0.25, z_base), (x, y0 + 0.25, z_eave), 0.35, 0.35)
        add_bar((x, y1 - 0.25, z_base), (x, y1 - 0.25, z_eave), 0.35, 0.35)
        # Rafters
        add_bar((x, y0, z_eave), (x, ymid, z_ridge), 0.30, 0.45)
        add_bar((x, y1, z_eave), (x, ymid, z_ridge), 0.30, 0.45)
        # Bottom tie chord & king post
        add_bar((x, y0 + 0.3, z_eave - 0.15), (x, y1 - 0.3, z_eave - 0.15), 0.16, 0.18)
        add_bar((x, ymid, z_eave - 0.15), (x, ymid, z_ridge), 0.16, 0.16)

    # Ridge purlin & eave struts
    add_bar((x0, ymid, z_ridge), (x1, ymid, z_ridge), 0.25, 0.25)
    add_bar((x0, y0 + 0.2, z_eave), (x1, y0 + 0.2, z_eave), 0.22, 0.22)
    add_bar((x0, y1 - 0.2, z_eave), (x1, y1 - 0.2, z_eave), 0.22, 0.22)

    mesh = bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    link_obj(obj, col)
    assign_mat(obj, mat_steel)
    return obj


def _add_gable_roof_and_cladding(
    name, x0, x1, y0, y1, z_plinth, z_win_top, z_eave, z_ridge, col, mats, add_skylights=True
):
    """Build lower masonry walls (+1 to +5m), window bands, upper corrugated cladding, gable roof, ridge vent, and gutters."""
    ymid = (y0 + y1) * 0.5
    lx = x1 - x0
    ly = y1 - y0
    cx = (x0 + x1) * 0.5
    cy = (y0 + y1) * 0.5
    wall_t = 0.25

    # Lower wall (+1.0 to +5.0m) with window openings represented by glazed band
    for side, wy in [("South", y0 + wall_t * 0.5), ("North", y1 - wall_t * 0.5)]:
        make_box(f"{name}_WallLower_{side}", (cx, wy, (z_plinth + 2.6) * 0.5), (lx, wall_t, 2.6 - z_plinth), col, mats["concrete_wall"])
        make_box(f"{name}_WallBandTop_{side}", (cx, wy, (4.8 + z_win_top) * 0.5), (lx, wall_t, z_win_top - 4.8), col, mats["concrete_wall"])
        # Window band (+2.6 to +4.8m)
        make_box(f"{name}_WindowBand_{side}", (cx, wy, 3.7), (lx - 4.0, 0.08, 2.1), col, mats["curtain_glass"])
        # Upper corrugated cladding (+5.0m to eave)
        make_box(f"{name}_Cladding_{side}", (cx, wy, (z_win_top + z_eave) * 0.5), (lx, 0.12, z_eave - z_win_top), col, mats["cladding"])

    # West & East gable end walls (rectangular lower + triangular gable)
    for side, wx in [("West", x0 + wall_t * 0.5), ("East", x1 - wall_t * 0.5)]:
        if name == "Shed1" and side == "West":
            # Split lower wall to leave a clear 6.0m open doorway at Y=14.5..20.5
            gap_y0, gap_y1 = y0 + 14.5, y0 + 20.5
            h1 = gap_y0 - y0
            h2 = y1 - gap_y1
            make_box(f"{name}_WallLower_{side}_S", (wx, y0 + h1 * 0.5, (z_plinth + z_win_top) * 0.5), (wall_t, h1, z_win_top - z_plinth), col, mats["concrete_wall"])
            make_box(f"{name}_WallLower_{side}_N", (wx, gap_y1 + h2 * 0.5, (z_plinth + z_win_top) * 0.5), (wall_t, h2, z_win_top - z_plinth), col, mats["concrete_wall"])
        else:
            make_box(f"{name}_WallLower_{side}", (wx, cy, (z_plinth + z_win_top) * 0.5), (wall_t, ly, z_win_top - z_plinth), col, mats["concrete_wall"])
        make_box(f"{name}_Cladding_{side}", (wx, cy, (z_win_top + z_eave) * 0.5), (0.12, ly, z_eave - z_win_top), col, mats["cladding"])
        # Gable triangle
        bm = bmesh.new()
        v1 = bm.verts.new((wx - 0.06, y0, z_eave))
        v2 = bm.verts.new((wx - 0.06, y1, z_eave))
        v3 = bm.verts.new((wx - 0.06, ymid, z_ridge))
        f = bm.faces.new((v1, v2, v3))
        res = bmesh.ops.extrude_face_region(bm, geom=[f])
        ev = [g for g in res["geom"] if isinstance(g, bmesh.types.BMVert)]
        bmesh.ops.translate(bm, verts=ev, vec=(0.12, 0.0, 0.0))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        mesh = bpy.data.meshes.new(f"{name}_Gable_{side}")
        bm.to_mesh(mesh)
        bm.free()
        obj = bpy.data.objects.new(f"{name}_Gable_{side}", mesh)
        link_obj(obj, col)
        assign_mat(obj, mats["cladding"])

    # Pitched roof sheets (with 0.5m overhang)
    oh = 0.5
    bm = bmesh.new()
    # South slope
    s_verts = [
        bm.verts.new((x0 - oh, y0 - oh, z_eave - 0.08)),
        bm.verts.new((x1 + oh, y0 - oh, z_eave - 0.08)),
        bm.verts.new((x1 + oh, ymid, z_ridge)),
        bm.verts.new((x0 - oh, ymid, z_ridge)),
    ]
    # North slope
    n_verts = [
        bm.verts.new((x0 - oh, ymid, z_ridge)),
        bm.verts.new((x1 + oh, ymid, z_ridge)),
        bm.verts.new((x1 + oh, y1 + oh, z_eave - 0.08)),
        bm.verts.new((x0 - oh, y1 + oh, z_eave - 0.08)),
    ]
    f1 = bm.faces.new(s_verts)
    f2 = bm.faces.new(n_verts)
    res = bmesh.ops.extrude_face_region(bm, geom=[f1, f2])
    ev = [g for g in res["geom"] if isinstance(g, bmesh.types.BMVert)]
    bmesh.ops.translate(bm, verts=ev, vec=(0.0, 0.0, 0.14))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    mesh = bpy.data.meshes.new(f"{name}_RoofSheet")
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(f"{name}_RoofSheet", mesh)
    link_obj(obj, col)
    assign_mat(obj, mats["roof_sheet"])

    # Continuous Ridge Ventilator (matching reference aerial & elevation)
    make_box(f"{name}_RidgeVent_Base", (cx, ymid, z_ridge + 0.35), (lx - 4.0, 1.4, 0.6), col, mats["cladding"])
    make_box(f"{name}_RidgeVent_Cap", (cx, ymid, z_ridge + 0.78), (lx - 3.6, 2.0, 0.15), col, mats["roof_sheet"])

    # Detailed Stainless-Steel Whirlybird / Turbo Roof Ventilators (curved turbine vanes + flashing base)
    bm_vent = bmesh.new()
    bm_flash = bmesh.new()
    from mathutils import Matrix
    for vx in range(int(x0 + 10), int(x1 - 6), 16):
        fx = float(vx)
        fz = z_ridge + 0.86
        # Rectangular galvanized roof flashing plate
        r = bmesh.ops.create_cube(bm_flash, size=1.0)
        bmesh.ops.scale(bm_flash, vec=(1.35, 1.65, 0.06), verts=r["verts"])
        bmesh.ops.translate(bm_flash, verts=r["verts"], vec=(fx, ymid, fz))
        # Cylindrical throat collar + neck ring
        r = bmesh.ops.create_cone(bm_vent, cap_ends=True, cap_tris=False, segments=20, radius1=0.34, radius2=0.34, depth=0.36)
        bmesh.ops.translate(bm_vent, verts=r["verts"], vec=(fx, ymid, fz + 0.21))
        # 18 curved/angled stainless turbine vanes arranged radially around the dome
        for k in range(18):
            ang = (k / 18.0) * math.tau
            vr = bmesh.ops.create_cube(bm_vent, size=1.0)
            bmesh.ops.scale(bm_vent, vec=(0.04, 0.14, 0.44), verts=vr["verts"])
            rot_m = Matrix.Rotation(ang, 3, "Z") @ Matrix.Rotation(math.radians(26), 3, "X") @ Matrix.Rotation(math.radians(14), 3, "Y")
            bmesh.ops.rotate(bm_vent, verts=vr["verts"], cent=(0, 0, 0), matrix=rot_m)
            bmesh.ops.translate(bm_vent, verts=vr["verts"], vec=(fx + math.cos(ang) * 0.44, ymid + math.sin(ang) * 0.44, fz + 0.56))
        # Riveted top stainless dome cap
        cap = bmesh.ops.create_cone(bm_vent, cap_ends=True, cap_tris=False, segments=20, radius1=0.45, radius2=0.38, depth=0.10)
        bmesh.ops.translate(bm_vent, verts=cap["verts"], vec=(fx, ymid, fz + 0.78))

    m_fl = bpy.data.meshes.new(f"{name}_TurboVent_Flashing")
    bm_flash.to_mesh(m_fl)
    bm_flash.free()
    o_fl = bpy.data.objects.new(f"{name}_TurboVent_Flashing", m_fl)
    link_obj(o_fl, col)
    assign_mat(o_fl, mats["steel_galv"])

    m_vt = bpy.data.meshes.new(f"{name}_TurboVents_Stainless")
    bm_vent.to_mesh(m_vt)
    bm_vent.free()
    for p in m_vt.polygons:
        p.use_smooth = True
    o_vt = bpy.data.objects.new(f"{name}_TurboVents_Stainless", m_vt)
    link_obj(o_vt, col)
    assign_mat(o_vt, mats["stainless_steel"])

    # Skylight strips on both slopes
    if add_skylights:
        slope_angle = math.atan2(z_ridge - z_eave, ly * 0.5)
        for sx in range(int(x0 + 8), int(x1 - 4), 12):
            for side_sign in (-1.0, 1.0):
                sy = ymid + side_sign * (ly * 0.25)
                sz = (z_eave + z_ridge) * 0.5 + 0.10
                sky = make_box(f"{name}_Skylight_{sx}_{int(side_sign)}", (float(sx), sy, sz), (2.2, 4.5, 0.08), col, mats["skylight"])
                sky.rotation_euler = (-side_sign * slope_angle, 0.0, 0.0)

    # Eaves Gutters & Downspouts
    for side, gy in [("South", y0 - oh), ("North", y1 + oh)]:
        make_box(f"{name}_Gutter_{side}", (cx, gy, z_eave - 0.18), (lx + 1.0, 0.28, 0.22), col, mats["steel_galv"])
        for dx in range(int(x0 + 8), int(x1 - 4), 24):
            make_cylinder(f"{name}_Downspout_{side}_{dx}", (float(dx), gy, (z_plinth + z_eave) * 0.5), 0.075, z_eave - z_plinth, col, mats["steel_galv"], segments=10)


def _add_shutter_and_canopy(name, x, y, w, h, axis, col, mats, open_door=True):
    """Add industrial rolling shutter (raised/open when open_door=True) + projecting canopy + side guides."""
    if axis == "X":
        if open_door:
            # Rolled-up shutter box at lintel + side guide rails
            make_box(f"{name}_ShutterBox", (x, y, 1.0 + h - 0.35), (w, 0.36, 0.7), col, mats["shutter_steel"])
            make_box(f"{name}_GuideL", (x - w * 0.5, y, 1.0 + h * 0.5), (0.15, 0.32, h), col, mats["steel_frame"])
            make_box(f"{name}_GuideR", (x + w * 0.5, y, 1.0 + h * 0.5), (0.15, 0.32, h), col, mats["steel_frame"])
        else:
            make_box(f"{name}_Shutter", (x, y, 1.0 + h * 0.5), (w, 0.28, h), col, mats["shutter_steel"])
        make_box(f"{name}_Canopy", (x, y - 0.9, 1.0 + h + 0.3), (w + 1.2, 2.0, 0.22), col, mats["orange_accent"])
    else:
        if open_door:
            make_box(f"{name}_ShutterBox", (x, y, 1.0 + h - 0.35), (0.36, w, 0.7), col, mats["shutter_steel"])
            make_box(f"{name}_GuideL", (x, y - w * 0.5, 1.0 + h * 0.5), (0.32, 0.15, h), col, mats["steel_frame"])
            make_box(f"{name}_GuideR", (x, y + w * 0.5, 1.0 + h * 0.5), (0.32, 0.15, h), col, mats["steel_frame"])
        else:
            make_box(f"{name}_Shutter", (x, y, 1.0 + h * 0.5), (0.28, w, h), col, mats["shutter_steel"])
        make_box(f"{name}_Canopy", (x - 0.9, y, 1.0 + h + 0.3), (2.0, w + 1.2, 0.22), col, mats["orange_accent"])


def build_shed_1(cad_data, mats):
    col = get_collection("02_Shed1_Architecture")
    b = cad_data["sheds"]["shed_1"]["bbox"]  # [0, 0, 136, 64]
    x0, y0, x1, y1 = b
    z_plinth, z_win, z_eave, z_ridge = 1.0, 5.0, 12.3, 15.5

    # Plinth & Concrete Floor Slab
    make_box("Shed1_Plinth", ((x0 + x1) * 0.5, (y0 + y1) * 0.5, 0.5), (x1 - x0 + 0.4, y1 - y0 + 0.4, 1.0), col, mats["concrete_plinth"])
    make_box("Shed1_Floor", ((x0 + x1) * 0.5, (y0 + y1) * 0.5, 1.02), (x1 - x0, y1 - y0, 0.06), col, mats["concrete_floor"])

    _add_portal_frames("Shed1_PortalFrames", x0, x1, y0, y1, 1.0, z_eave, z_ridge, 8.0, col, mats["steel_frame"])
    _add_gable_roof_and_cladding("Shed1", x0, x1, y0, y1, z_plinth, z_win, z_eave, z_ridge, col, mats, add_skylights=True)

    # Interior central column line along Y=32m (clear 32m dual-span portal)
    for x in range(int(x0 + 8), int(x1), 16):
        make_box(f"Shed1_MidCol_{x}", (float(x), 32.0, 7.2), (0.40, 0.40, 12.4), col, mats["steel_frame"])

    # Rolling shutters & folding doors (from elevation & floor plan)
    _add_shutter_and_canopy("Shed1_West_Shutter_FG", x0, 17.5, 6.0, 5.0, "Y", col, mats)
    _add_shutter_and_canopy("Shed1_West_Shutter_South", x0, 8.0, 4.5, 4.5, "Y", col, mats)
    _add_shutter_and_canopy("Shed1_East_Shutter_1", x1, 16.0, 5.0, 4.8, "Y", col, mats)
    _add_shutter_and_canopy("Shed1_North_Shutter_1", 52.0, y1, 5.5, 4.8, "X", col, mats)


def build_shed_2(cad_data, mats):
    col = get_collection("04_Shed2_Boiler_Reels_Scrap")
    b = cad_data["sheds"]["shed_2"]["bbox"]  # [0, -15, 136, 0]
    x0, y0, x1, y1 = b
    cx, cy = (x0 + x1) * 0.5, (y0 + y1) * 0.5
    z_plinth, z_eave_s, z_eave_n = 1.0, 9.5, 12.3

    make_box("Shed2_Plinth", (cx, cy, 0.5), (x1 - x0 + 0.4, y1 - y0 + 0.4, 1.0), col, mats["concrete_plinth"])
    make_box("Shed2_Floor", (cx, cy, 1.02), (x1 - x0, y1 - y0, 0.06), col, mats["concrete_floor"])

    # South wall (+1 to +5m concrete + cladding to +9.5m)
    make_box("Shed2_WallLower_South", (cx, y0 + 0.12, 3.0), (x1 - x0, 0.25, 4.0), col, mats["concrete_wall"])
    make_box("Shed2_Cladding_South", (cx, y0 + 0.12, 7.25), (x1 - x0, 0.12, 4.5), col, mats["cladding"])
    for side, wx in [("West", x0 + 0.12), ("East", x1 - 0.12)]:
        make_box(f"Shed2_Wall_{side}", (wx, cy, 5.25), (0.25, y1 - y0, 8.5), col, mats["cladding"])

    # Lean-to roof sloping from +9.5m (south) to +12.3m (north)
    bm = bmesh.new()
    v1 = bm.verts.new((x0 - 0.5, y0 - 0.5, z_eave_s))
    v2 = bm.verts.new((x1 + 0.5, y0 - 0.5, z_eave_s))
    v3 = bm.verts.new((x1 + 0.5, y1, z_eave_n))
    v4 = bm.verts.new((x0 - 0.5, y1, z_eave_n))
    f = bm.faces.new((v1, v2, v3, v4))
    res = bmesh.ops.extrude_face_region(bm, geom=[f])
    ev = [g for g in res["geom"] if isinstance(g, bmesh.types.BMVert)]
    bmesh.ops.translate(bm, verts=ev, vec=(0.0, 0.0, 0.14))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    mesh = bpy.data.meshes.new("Shed2_RoofSheet")
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new("Shed2_RoofSheet", mesh)
    link_obj(obj, col)
    assign_mat(obj, mats["roof_sheet"])

    # Portal columns along south wall
    for x in range(0, 137, 8):
        make_box(f"Shed2_Col_{x}", (float(x), y0 + 0.25, 5.25), (0.32, 0.32, 8.5), col, mats["steel_frame"])

    # Reel unloading & scrap shutters on south wall
    _add_shutter_and_canopy("Shed2_Shutter_Unloading", 52.0, y0, 6.0, 4.5, "X", col, mats)
    _add_shutter_and_canopy("Shed2_Shutter_Scrap", 118.0, y0, 5.0, 4.5, "X", col, mats)


def build_shed_3(cad_data, mats):
    col = get_collection("05_Shed3_Metal_Wood_Pallets")
    s3 = cad_data["sheds"]["shed_3"]
    b = s3["bbox"]
    x0, y0, x1, y1 = b
    z_plinth, z_win, z_eave, z_ridge = 1.0, 5.0, 12.5, 15.5

    # Exact CAD clipped polygon for plinth & floor slab
    extrude_polygon("Shed3_Plinth", s3["pts"], 0.0, 1.0, col, mats["concrete_plinth"])
    extrude_polygon("Shed3_Floor", s3["pts"], 1.0, 1.05, col, mats["concrete_floor"])

    _add_portal_frames("Shed3_PortalFrames", x0, x1 - 16.0, y0, y1, 1.0, z_eave, z_ridge, 8.0, col, mats["steel_frame"])
    _add_gable_roof_and_cladding("Shed3", x0, x1 - 16.0, y0, y1, z_plinth, z_win, z_eave, z_ridge, col, mats, add_skylights=True)

    _add_shutter_and_canopy("Shed3_West_Shutter", x0, (y0 + y1) * 0.5, 5.0, 4.5, "Y", col, mats)
    _add_shutter_and_canopy("Shed3_North_Shutter_Despatch", 42.0, y1, 5.5, 4.5, "X", col, mats)


def build_shed_4(cad_data, mats):
    col = get_collection("06_Shed4_Warehouse")
    b = cad_data["sheds"]["shed_4"]["bbox"]
    x0, y0, x1, y1 = b
    z_plinth, z_win, z_eave, z_ridge = 1.0, 5.0, 12.5, 15.5
    cx, cy = (x0 + x1) * 0.5, (y0 + y1) * 0.5

    make_box("Shed4_Plinth", (cx, cy, 0.5), (x1 - x0 + 0.4, y1 - y0 + 0.4, 1.0), col, mats["concrete_plinth"])
    make_box("Shed4_Floor", (cx, cy, 1.02), (x1 - x0, y1 - y0, 0.06), col, mats["concrete_floor"])

    _add_portal_frames("Shed4_PortalFrames", x0, x1, y0, y1, 1.0, z_eave, z_ridge, 8.0, col, mats["steel_frame"])
    _add_gable_roof_and_cladding("Shed4", x0, x1, y0, y1, z_plinth, z_win, z_eave, z_ridge, col, mats, add_skylights=True)
    _add_shutter_and_canopy("Shed4_West_Shutter", x0, cy, 5.5, 4.8, "Y", col, mats)


def build_office_g1(cad_data, mats):
    """Build Office G+1 (507.6 sq.m., 28.2 x 18.0 m) at exact CAD anchor (24.7, -62.7)."""
    col = get_collection("07_Office_G1")
    ox, oy = 24.7, -62.7
    w, d = 28.2, 18.0  # 507.6 sq.m.
    h_gf, h_ff = 4.0, 4.0

    # Plinth + Steps
    make_box("Office_Plinth", (ox, oy, 0.5), (w + 0.8, d + 0.8, 1.0), col, mats["concrete_plinth"])
    for s in range(5):
        make_box(f"Office_Entry_Step_{s}", (ox - w * 0.5 - 0.5 - s * 0.35, oy, 0.9 - s * 0.18), (0.38, 4.2, 0.2), col, mats["concrete_plinth"])

    # Floor & Roof Slabs
    make_box("Office_GF_Slab", (ox, oy, 1.05), (w, d, 0.12), col, mats["concrete_floor"])
    make_box("Office_FF_Slab", (ox, oy, 1.0 + h_gf), (w + 0.4, d + 0.4, 0.25), col, mats["concrete_wall"])
    make_box("Office_Roof_Slab", (ox, oy, 1.0 + h_gf + h_ff), (w + 0.8, d + 0.8, 0.35), col, mats["concrete_wall"])

    # Architectural Orange/Grey Fascia Frame (matching reference renders)
    make_box("Office_Fascia_Top", (ox, oy - d * 0.5 - 0.25, 1.0 + h_gf + h_ff + 0.25), (w + 1.0, 0.6, 0.65), col, mats["orange_accent"])
    make_box("Office_Fascia_Mid", (ox, oy - d * 0.5 - 0.25, 1.0 + h_gf), (w + 0.8, 0.55, 0.45), col, mats["orange_accent"])
    make_box("Office_Fascia_West", (ox - w * 0.5 - 0.25, oy - d * 0.5 - 0.25, 5.1), (0.6, 0.6, 8.4), col, mats["orange_accent"])
    make_box("Office_Fascia_East", (ox + w * 0.5 + 0.25, oy - d * 0.5 - 0.25, 5.1), (0.6, 0.6, 8.4), col, mats["orange_accent"])

    # Glass Curtain Walls (West & South facades)
    make_box("Office_Curtain_South", (ox, oy - d * 0.5 + 0.1, 1.0 + (h_gf + h_ff) * 0.5), (w - 0.6, 0.12, h_gf + h_ff - 0.4), col, mats["curtain_glass"])
    make_box("Office_Curtain_West", (ox - w * 0.5 + 0.1, oy, 1.0 + (h_gf + h_ff) * 0.5), (0.12, d - 0.6, h_gf + h_ff - 0.4), col, mats["curtain_glass"])
    # Mullions
    for mx in range(-12, 13, 3):
        make_box(f"Office_Mullion_S_{mx}", (ox + mx, oy - d * 0.5 + 0.05, 5.0), (0.08, 0.18, h_gf + h_ff), col, mats["control_panel"])
    # North & East solid walls with windows
    make_box("Office_Wall_North", (ox, oy + d * 0.5 - 0.12, 5.0), (w, 0.25, h_gf + h_ff), col, mats["concrete_wall"])
    make_box("Office_Wall_East", (ox + w * 0.5 - 0.12, oy, 5.0), (0.25, d, h_gf + h_ff), col, mats["concrete_wall"])

    # Interior Partitions (Reception, MD/CEO/Director Cabins, Conference, Accounts, Pantry, Staircase)
    make_box("Office_GF_Corridor_Wall", (ox, oy, 2.9), (w - 2.0, 0.15, 3.6), col, mats["concrete_wall"])
    for px in (-7.0, 0.0, 7.0):
        make_box(f"Office_GF_Part_{px}", (ox + px, oy + 4.0, 2.9), (0.15, 8.0, 3.6), col, mats["concrete_wall"])
        make_box(f"Office_FF_Part_{px}", (ox + px, oy + 4.0, 6.9), (0.15, 8.0, 3.6), col, mats["concrete_wall"])

    # Interior Staircase (East bay)
    for st in range(14):
        make_box(
            f"Office_Stair_{st}",
            (ox + w * 0.5 - 3.5 + st * 0.24, oy + 5.5, 1.15 + st * 0.28),
            (0.28, 1.8, 0.16),
            col,
            mats["concrete_plinth"],
        )
