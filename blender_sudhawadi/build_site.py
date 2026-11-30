"""
Site Development Builder (Clean, Clipped Inside Compound Boundary):
- Plot boundary & compound wall (with open main entrance gate)
- Sudha River channel & water surface
- Clean Entrance Driveway + 12m Internal Roads (strictly inside boundary, zero wall clipping!)
- White dashed lane markings, zebra crosswalks, yellow painted curbs & planting beds
- Realistic multi-branch trees & garden shrubs along driveway, green belt & river
- Delivery box trucks, Security Cabins & Labour Housing (G+6)
"""
import math
import random
import bpy
import bmesh
from mathutils import Matrix
from mesh_utils import (
    get_collection,
    make_box,
    make_cylinder,
    extrude_polygon,
    make_wall_along_pts,
    link_obj,
    assign_mat,
)


def _create_realistic_tree(name, x, y, scale, rng, col, mats):
    """Build a natural multi-branch deciduous tree with clustered organic foliage puffs."""
    bm_wood = bmesh.new()
    trunk_h = 2.6 * scale
    # Tapered main trunk
    ret = bmesh.ops.create_cone(
        bm_wood, cap_ends=True, cap_tris=False, segments=8,
        radius1=0.20 * scale, radius2=0.11 * scale, depth=trunk_h
    )
    bmesh.ops.translate(bm_wood, verts=ret["verts"], vec=(x, y, trunk_h * 0.5))

    # 4 diverging upper limbs
    crown_centers = [(0.0, 0.0, trunk_h + 1.85 * scale, 1.45 * scale)]
    for i in range(4):
        ang = i * (math.pi * 0.5) + rng.uniform(-0.35, 0.35)
        br_len = 1.6 * scale
        bx = math.cos(ang) * 0.55 * scale
        by = math.sin(ang) * 0.55 * scale
        bz = trunk_h + 0.55 * scale
        r = bmesh.ops.create_cone(
            bm_wood, cap_ends=True, cap_tris=False, segments=6,
            radius1=0.09 * scale, radius2=0.04 * scale, depth=br_len
        )
        tilt = Matrix.Rotation(ang, 3, "Z") @ Matrix.Rotation(math.radians(38), 3, "Y")
        bmesh.ops.rotate(bm_wood, verts=r["verts"], cent=(0, 0, 0), matrix=tilt)
        bmesh.ops.translate(bm_wood, verts=r["verts"], vec=(x + bx, y + by, bz))
        crown_centers.append((
            math.cos(ang) * 1.15 * scale,
            math.sin(ang) * 1.15 * scale,
            trunk_h + (1.25 + rng.uniform(0.0, 0.65)) * scale,
            rng.uniform(0.95, 1.25) * scale,
        ))

    m_wood = bpy.data.meshes.new(f"{name}_Wood")
    bm_wood.to_mesh(m_wood)
    bm_wood.free()
    o_wood = bpy.data.objects.new(f"{name}_Wood", m_wood)
    link_obj(o_wood, col)
    assign_mat(o_wood, mats["bark"])

    # Organic clustered foliage crown (7-9 bumpy sub-clusters)
    bm_leaf = bmesh.new()
    for cx, cy, cz, cr in crown_centers:
        for _ in range(2):
            ox = cx + rng.uniform(-0.35, 0.35) * scale
            oy = cy + rng.uniform(-0.35, 0.35) * scale
            oz = cz + rng.uniform(-0.25, 0.30) * scale
            r = bmesh.ops.create_icosphere(bm_leaf, subdivisions=2, radius=cr * rng.uniform(0.75, 1.05))
            # Slightly organic non-spherical perturbation
            for v in r["verts"]:
                v.co.x *= rng.uniform(0.86, 1.16)
                v.co.y *= rng.uniform(0.86, 1.16)
                v.co.z *= rng.uniform(0.82, 1.12)
            bmesh.ops.translate(bm_leaf, verts=r["verts"], vec=(x + ox, y + oy, oz))

    m_leaf = bpy.data.meshes.new(f"{name}_Canopy")
    bm_leaf.to_mesh(m_leaf)
    bm_leaf.free()
    for p in m_leaf.polygons:
        p.use_smooth = True
    o_leaf = bpy.data.objects.new(f"{name}_Canopy", m_leaf)
    link_obj(o_leaf, col)
    assign_mat(o_leaf, mats["foliage_light"] if rng.random() > 0.45 else mats["foliage"])


def _create_shrubs_batched(spots, rng, col, mat):
    """Build low ornamental shrubs along entrance driveway planting strips in one mesh."""
    bm = bmesh.new()
    for sx, sy, sc in spots:
        for _ in range(3):
            r = bmesh.ops.create_icosphere(bm, subdivisions=2, radius=0.48 * sc * rng.uniform(0.8, 1.15))
            for v in r["verts"]:
                v.co.z *= 0.68
            bmesh.ops.translate(
                bm,
                verts=r["verts"],
                vec=(sx + rng.uniform(-0.3, 0.3), sy + rng.uniform(-0.3, 0.3), 0.32 * sc),
            )
    mesh = bpy.data.meshes.new("Site_Ornamental_Shrubs")
    bm.to_mesh(mesh)
    bm.free()
    for p in mesh.polygons:
        p.use_smooth = True
    obj = bpy.data.objects.new("Site_Ornamental_Shrubs", mesh)
    link_obj(obj, col)
    assign_mat(obj, mat)


def _build_delivery_truck(name, x, y, rot_z, col, mats):
    """Build a clean industrial white cargo box-truck (matching entrance reference)."""
    # Cargo box
    make_box(f"{name}_Cargo", (x, y, 2.25), (6.4, 2.45, 2.75), col, mats["truck_white"], rot_z=rot_z, bevel=0.04)
    make_box(f"{name}_BrandStripe", (x, y, 2.25), (6.44, 2.48, 0.32), col, mats["econovus_green"], rot_z=rot_z)
    # Chassis rail
    make_box(f"{name}_Chassis", (x + 0.6, y, 0.72), (8.2, 2.15, 0.35), col, mats["cast_iron"], rot_z=rot_z)
    # Cab (at +X end before rotation)
    dx_cab = 4.35 * math.cos(rot_z)
    dy_cab = 4.35 * math.sin(rot_z)
    make_box(f"{name}_Cab", (x + dx_cab, y + dy_cab, 1.85), (2.1, 2.35, 2.15), col, mats["truck_white"], rot_z=rot_z, bevel=0.08)
    make_box(f"{name}_Windshield", (x + dx_cab + 0.98 * math.cos(rot_z), y + dy_cab + 0.98 * math.sin(rot_z), 2.15), (0.18, 2.05, 0.85), col, mats["curtain_glass"], rot_z=rot_z)
    # 6 Rubber wheels
    for lx in (-2.2, -0.9, 4.3):
        for ly in (-1.18, 1.18):
            wx = x + lx * math.cos(rot_z) - ly * math.sin(rot_z)
            wy = y + lx * math.sin(rot_z) + ly * math.cos(rot_z)
            w = make_cylinder(f"{name}_Wheel_{lx}_{ly}", (wx, wy, 0.52), 0.52, 0.32, col, mats["dark_rubber"], segments=16, axis="Y")
            w.rotation_euler = (math.pi * 0.5, 0.0, rot_z)


def build_site(cad_data, mats):
    col = get_collection("01_Site_Environment")
    col_housing = get_collection("08_Labour_Housing")

    # 1. Surrounding terrain ground plane (soft green/earth rural Khed landscape)
    make_box("Terrain_Ground", (40.0, 0.0, -0.35), (800.0, 800.0, 0.4), col, mats["terrain"])

    # 2. Site plot pad & compound wall (leave main west entrance open!)
    sb = cad_data.get("site_boundary")
    if sb:
        pts = sb["pts"]
        extrude_polygon("Site_Plot_Pad", pts, -0.15, 0.0, col, mats["paver"])
        # Open polyline excluding the west entrance opening between pts[-1] and pts[0]
        make_wall_along_pts(
            "Site_Boundary_Wall",
            pts,
            thickness=0.30,
            z_bottom=0.0,
            z_top=2.5,
            col=col,
            mat=mats["concrete_wall"],
            closed=False,
        )

    # 3. Sudha River
    river = cad_data.get("sudha_river")
    if river:
        extrude_polygon("Sudha_River_Bed", river["pts"], -2.2, -0.8, col, mats["terrain"])
        extrude_polygon("Sudha_River_Water", river["pts"], -0.8, -0.45, col, mats["river_water"])

    # 4. Clean Entrance Driveway & Internal Roads (STRICTLY INSIDE COMPOUND WALL — zero clipping!)
    drive = cad_data.get("entrance_driveway")
    if drive:
        extrude_polygon("Entrance_Driveway", drive["pts"], 0.0, 0.045, col, mats["asphalt"])

    # 12m wide internal road running N-S west of Sheds 1-2 (X: -17.5 to -5.5, Y: -27.5 to +67.5 — cleanly inside!)
    make_box("Internal_Road_12m_NS", (-11.5, 20.0, 0.025), (12.0, 95.0, 0.05), col, mats["asphalt"])
    # Clean E-W logistics road between Shed 2 & Shed 3 (X: -17.5 to 138.0, Y: -27.0 to -15.0)
    make_box("Internal_Road_Shed2_Shed3", (60.25, -21.0, 0.025), (155.5, 12.0, 0.05), col, mats["asphalt"])
    # Clean E-W road south of Shed 3 / north of Shed 4 (X: 5.0 to 112.0, Y: -58.5 to -53.5 — inside SW boundary!)
    make_box("Internal_Road_Shed3_Shed4", (58.5, -56.0, 0.025), (107.0, 5.2, 0.05), col, mats["asphalt"])

    # Entrance Driveway crisp white dashed centerline + zebra crosswalk + painted yellow curbs + planting beds
    for dx in range(-104, -22, 6):
        make_box(f"Driveway_CenterDash_{dx}", (float(dx), 20.5, 0.055), (2.8, 0.16, 0.01), col, mats["road_white"])
    # Zebra crosswalk where Entrance Driveway meets 12m internal road (X = -20.5)
    for zy in range(13, 29, 2):
        make_box(f"Driveway_Zebra_{zy}", (-20.0, float(zy), 0.056), (2.6, 0.65, 0.01), col, mats["road_white"])
    # Painted yellow curbs & soil planting beds flanking Entrance Driveway (matching reference!)
    for side_name, cy, bed_y in [("South", 10.6, 8.8), ("North", 30.8, 32.6)]:
        make_box(f"Driveway_Curb_{side_name}", (-66.0, cy, 0.12), (82.0, 0.28, 0.20), col, mats["curb_yellow"])
        make_box(f"Driveway_EdgeLine_{side_name}", (-66.0, cy + (0.45 if side_name == "South" else -0.45), 0.055), (82.0, 0.12, 0.01), col, mats["road_white"])
        make_box(f"Driveway_PlantBed_{side_name}", (-66.0, bed_y, 0.06), (82.0, 3.2, 0.12), col, mats["soil_bed"])

    # Road center dashed white markings along 12m N-S road (only inside Y = -24 to +64)
    for y in range(-22, 64, 6):
        make_box(f"Road_Stripe_NS_{y}", (-11.5, float(y), 0.055), (0.16, 2.8, 0.01), col, mats["road_white"])
    # Road center dashed white markings along Shed 2/3 E-W road
    for x in range(-4, 134, 8):
        make_box(f"Road_Stripe_EW_{x}", (float(x), -21.0, 0.055), (3.2, 0.16, 0.01), col, mats["road_white"])

    # Clean parking bays along west side of 12m road (strictly inside Y = 34..62)
    for i in range(6):
        py = 36.0 + i * 4.5
        make_box(f"Parking_Bay_Line_{i}", (-20.2, py, 0.055), (4.6, 0.12, 0.01), col, mats["road_white"])

    # Main Entrance Architectural Gate Portal (Econovus Green & White)
    for gy in (10.5, 31.0):
        make_box(f"MainGate_Pillar_{gy:.1f}", (-106.0, gy, 2.6), (1.1, 1.1, 5.2), col, mats["concrete_wall"], bevel=0.04)
    make_box("MainGate_HeaderBeam", (-106.0, 20.75, 5.35), (1.3, 21.8, 1.15), col, mats["econovus_green"], bevel=0.04)

    # 5. Green Belt & Open Spaces
    gb = cad_data.get("green_belt_east")
    if gb:
        extrude_polygon("Green_Belt_East", gb["pts"], 0.0, 0.05, col, mats["grass"])
    os_se = cad_data.get("open_space_se")
    if os_se:
        extrude_polygon("Open_Space_SE", os_se["pts"], 0.0, 0.05, col, mats["grass"])
    make_box("Green_Belt_South_Lawn", (95.0, -98.0, 0.025), (105.0, 14.0, 0.05), col, mats["grass"])
    make_box("Green_Belt_North_Lawn", (58.0, 68.0, 0.025), (145.0, 4.0, 0.05), col, mats["grass"])

    # 6. Realistic Multi-Branch Trees & Garden Shrubs along Driveway, Green Belt, River & Surroundings
    rng = random.Random(42)
    tree_spots = []
    shrub_spots = []

    # Neat avenue of trees + shrubs along BOTH sides of Entrance Driveway (matching Image 2!)
    for x in range(-100, -26, 11):
        tree_spots.append((float(x), 8.8 + rng.uniform(-0.3, 0.3)))
        tree_spots.append((float(x), 32.6 + rng.uniform(-0.3, 0.3)))
        shrub_spots.append((float(x) + 5.2, 9.0, rng.uniform(0.85, 1.25)))
        shrub_spots.append((float(x) + 5.2, 32.4, rng.uniform(0.85, 1.25)))

    # Lush Green Belt & Sudha River bank trees
    for y in range(-88, 72, 11):
        tree_spots.append((158.0 + rng.uniform(-3, 3), float(y) + rng.uniform(-2, 2)))
        tree_spots.append((176.0 + rng.uniform(-4, 4), float(y) + rng.uniform(-2, 2)))
        tree_spots.append((218.0 + rng.uniform(-5, 5), float(y) + rng.uniform(-3, 3)))  # Far river bank
    # South 15m margin & north perimeter trees
    for x in range(30, 162, 12):
        tree_spots.append((float(x), -96.5 + rng.uniform(-2, 2)))
    for x in range(-20, 145, 15):
        tree_spots.append((float(x), 74.0 + rng.uniform(-1.5, 1.5)))

    for idx, (tx, ty) in enumerate(tree_spots):
        _create_realistic_tree(f"Tree_{idx:02d}", tx, ty, rng.uniform(0.88, 1.32), rng, col, mats)
    _create_shrubs_batched(shrub_spots, rng, col, mats["foliage_light"])

    # 7. Delivery Trucks (Entrance Driveway & Shed 2/3 Logistics Road)
    _build_delivery_truck("Truck_Entrance_01", -42.0, 24.0, 0.0, col, mats)
    _build_delivery_truck("Truck_Logistics_02", 44.0, -19.0, 0.0, col, mats)
    _build_delivery_truck("Truck_Despatch_03", 104.0, -22.5, math.pi, col, mats)

    # 8. Security Cabins
    make_box("Security_Cabin_Main_Base", (-24.6, 45.1, 0.3), (4.2, 3.2, 0.6), col, mats["concrete_plinth"])
    make_box("Security_Cabin_Main_Body", (-24.6, 45.1, 1.8), (4.0, 3.0, 2.4), col, mats["concrete_wall"])
    make_box("Security_Cabin_Main_Glass", (-24.6, 45.1, 2.0), (4.05, 2.2, 1.2), col, mats["curtain_glass"])
    make_box("Security_Cabin_Main_Roof", (-24.6, 45.1, 3.15), (4.8, 3.8, 0.25), col, mats["orange_accent"])

    make_box("Security_Cabin_South_Body", (4.2, -37.5, 1.5), (3.6, 2.8, 3.0), col, mats["concrete_wall"])
    make_box("Security_Cabin_South_Roof", (4.2, -37.5, 3.1), (4.2, 3.4, 0.2), col, mats["roof_sheet"])

    # 9. Labour Housing (G+6, 250 sq.m. footprint)
    lx, ly = -21.0, 82.0
    lw, ld = 20.0, 12.5
    lh = 21.0
    make_box("Labour_Housing_Plinth", (lx, ly, 0.5), (lw + 0.6, ld + 0.6, 1.0), col_housing, mats["concrete_plinth"])
    make_box("Labour_Housing_Core", (lx, ly, 1.0 + lh * 0.5), (lw, ld, lh), col_housing, mats["concrete_wall"])
    for floor in range(7):
        fz = 1.0 + floor * 3.0
        make_box(f"Labour_Slab_{floor}", (lx, ly, fz + 2.95), (lw + 0.4, ld + 0.4, 0.18), col_housing, mats["concrete_plinth"])
        make_box(f"Labour_Win_{floor}", (lx, ly, fz + 1.5), (lw + 0.05, ld - 1.5, 1.2), col_housing, mats["curtain_glass"])
    make_box("Labour_Housing_Parapet", (lx, ly, 1.0 + lh + 0.45), (lw + 0.4, ld + 0.4, 0.9), col_housing, mats["concrete_wall"])
