"""
Shed 2 (Thermax Combipac Boiler, Fully Automatic Starch Glue Kitchen, 936-Ton 3-Stack Reels,
Scrap/Baler) and Shed 3 (6 Qingdao Saifan Nailless Plywood Crate Machines, Wood Master 1-3,
Panel Saw, Metal Section, and Slatted FG Pallet Storage) Builder.
Upgraded to match all reference videos and Unit II shed machines.pdf / warehouse_interiors.pdf.
"""
import math
import bpy
import bmesh
from mesh_utils import (
    get_collection,
    make_box,
    make_cylinder,
    make_cone,
    make_pipe_run,
    make_handrail_loop,
    make_stairs,
    link_obj,
    assign_mat,
)


ZF = 1.05


def _build_shed2_reels_batched(reels, col, mat_paper, mat_core):
    """Build all 3-stack cylindrical paper reels from exact CAD circle centers in a single batched mesh."""
    bm_paper = bmesh.new()
    bm_core = bmesh.new()
    tier_h = 1.40
    for rc in reels:
        rx, ry, r = rc["x"], rc["y"], min(rc["r"] * 0.96, 0.86)
        for tier in range(3):
            zc = ZF + tier * tier_h + tier_h * 0.5
            ret = bmesh.ops.create_cone(
                bm_paper,
                cap_ends=True,
                cap_tris=False,
                segments=20,
                radius1=r,
                radius2=r,
                depth=tier_h - 0.04,
            )
            bmesh.ops.translate(bm_paper, verts=ret["verts"], vec=(rx, ry, zc))
            if tier == 2:
                cret = bmesh.ops.create_cone(
                    bm_core,
                    cap_ends=True,
                    cap_tris=False,
                    segments=12,
                    radius1=0.14,
                    radius2=0.14,
                    depth=0.06,
                )
                bmesh.ops.translate(bm_core, verts=cret["verts"], vec=(rx, ry, ZF + 3 * tier_h - 0.02))

    m1 = bpy.data.meshes.new("Shed2_936Ton_Reels_3Stack")
    bm_paper.to_mesh(m1)
    bm_paper.free()
    for p in m1.polygons:
        p.use_smooth = True
    o1 = bpy.data.objects.new("Shed2_936Ton_Reels_3Stack", m1)
    link_obj(o1, col)
    assign_mat(o1, mat_paper)

    m2 = bpy.data.meshes.new("Shed2_Reel_Cores")
    bm_core.to_mesh(m2)
    bm_core.free()
    o2 = bpy.data.objects.new("Shed2_Reel_Cores", m2)
    link_obj(o2, col)
    assign_mat(o2, mat_core)


def _build_thermax_combipac_boiler(bx, by, col, mats):
    """
    Thermax Combipac Hybrid Steam Boiler (ref: xixF8WwSOhQ).
    Includes insulated aluminum-clad pressure drum, red Thermax end flanges, lower biomass
    combustor furnace, fuel hopper + inclined screw feeder, cyclone dust collector, ID fan,
    tall galvanized chimney, feedwater tank/pumps, overhead steam header & PLC cabinet.
    """
    # Raised concrete plinth + safety hazard perimeter strip
    make_box("Boiler_Plinth", (bx, by, ZF + 0.22), (11.2, 5.4, 0.44), col, mats["concrete_plinth"])
    make_box("Boiler_HazardStrip", (bx, by - 2.75, ZF + 0.02), (11.4, 0.22, 0.02), col, mats["safety_hazard"])

    # Lower rectangular biomass furnace / firebox (dark cast iron + refractory doors)
    make_box("Boiler_Furnace", (bx - 1.2, by, ZF + 1.35), (5.2, 2.75, 1.85), col, mats["cast_iron"], bevel=0.04)
    make_box("Boiler_FireDoor", (bx - 3.85, by, ZF + 1.25), (0.18, 1.35, 1.15), col, mats["thermax_red"], bevel=0.02)

    # Upper horizontal insulated boiler pressure drum (brushed aluminum cladding)
    make_cylinder("Boiler_PressureDrum", (bx - 0.6, by, ZF + 2.95), 1.35, 6.4, col, mats["boiler_cladding"], segments=28, axis="X")
    # Thermax signature red end rings & bolted front smoke-box door
    make_cylinder("Boiler_FrontFlange", (bx - 3.85, by, ZF + 2.95), 1.40, 0.22, col, mats["thermax_red"], segments=28, axis="X")
    make_cylinder("Boiler_RearFlange", (bx + 2.65, by, ZF + 2.95), 1.40, 0.22, col, mats["thermax_red"], segments=28, axis="X")
    make_cylinder("Boiler_SmokeBoxDoor", (bx - 4.02, by, ZF + 2.95), 1.05, 0.16, col, mats["cast_iron"], segments=24, axis="X")
    # Top steam dome + twin safety relief valves
    make_cylinder("Boiler_SteamDome", (bx - 0.6, by, ZF + 4.45), 0.42, 0.72, col, mats["boiler_cladding"], segments=18)
    for vx in (-0.25, 0.25):
        make_cylinder(f"Boiler_SafetyValve_{vx:.2f}", (bx - 0.6 + vx, by, ZF + 4.95), 0.09, 0.42, col, mats["brass_roller"], segments=12)

    # Biomass Fuel Hopper (inverted pyramid/cone) + Inclined Screw Feeder on West side
    make_cone("Boiler_FuelHopper", (bx - 5.4, by + 0.8, ZF + 2.05), 0.35, 1.15, 1.65, col, mats["machinery_blue"], segments=4)
    make_box("Boiler_HopperFrame", (bx - 5.4, by + 0.8, ZF + 0.72), (1.6, 1.6, 1.10), col, mats["steel_frame"])
    make_pipe_run(
        "Boiler_ScrewFeeder",
        [(bx - 5.4, by + 0.8, ZF + 1.15), (bx - 3.8, by + 0.2, ZF + 1.45)],
        0.18,
        col,
        mats["machinery_steel"],
    )

    # Cyclone Dust Collector (signature conical separator) + ID Fan + Exhaust Ducting
    cx, cy = bx + 4.1, by + 0.6
    make_cylinder("Boiler_Cyclone_Top", (cx, cy, ZF + 3.45), 0.92, 1.75, col, mats["machinery_blue"], segments=22)
    make_cone("Boiler_Cyclone_Cone", (cx, cy, ZF + 1.72), 0.24, 0.92, 1.72, col, mats["machinery_blue"], segments=22)
    make_box("Boiler_Cyclone_AshBin", (cx, cy, ZF + 0.62), (0.85, 0.85, 0.75), col, mats["cast_iron"])
    # ID Fan volute housing + motor
    make_cylinder("Boiler_IDFan", (cx + 1.45, cy - 0.5, ZF + 1.25), 0.62, 0.48, col, mats["thermax_red"], segments=18, axis="Y")
    make_cylinder("Boiler_IDFanMotor", (cx + 1.45, cy - 1.15, ZF + 1.15), 0.26, 0.65, col, mats["machinery_green"], segments=14, axis="Y")
    # Flue gas ducting: Boiler rear -> Cyclone -> ID Fan -> Chimney
    make_pipe_run(
        "Boiler_FlueDuct_1",
        [(bx + 2.65, by, ZF + 2.95), (cx - 0.5, cy, ZF + 3.65)],
        0.34,
        col,
        mats["cast_iron"],
    )
    make_pipe_run(
        "Boiler_FlueDuct_2",
        [(cx, cy, ZF + 4.35), (cx + 1.45, cy - 0.5, ZF + 4.35), (cx + 1.45, cy - 0.5, ZF + 1.75)],
        0.32,
        col,
        mats["steel_galv"],
    )
    # Tall Galvanized Chimney Stack (16.5 m) with aviation red collar
    ch_x, ch_y = cx + 2.3, cy - 0.5
    make_cylinder("Boiler_Chimney", (ch_x, ch_y, ZF + 8.5), 0.52, 16.5, col, mats["steel_galv"], segments=22)
    make_cylinder("Boiler_Chimney_RedBand", (ch_x, ch_y, ZF + 14.5), 0.54, 1.2, col, mats["thermax_red"], segments=22)
    make_pipe_run("Boiler_Chimney_Breech", [(cx + 1.45, cy - 0.5, ZF + 1.25), (ch_x, ch_y, ZF + 1.65)], 0.34, col, mats["steel_galv"])

    # Feedwater Tank + Twin Feed Pumps (South-East)
    make_cylinder("Boiler_FeedwaterTank", (bx + 1.8, by - 1.85, ZF + 1.95), 0.72, 2.4, col, mats["stainless_steel"], segments=20, axis="X")
    for px in (bx + 0.9, bx + 2.4):
        make_cylinder(f"Boiler_FeedPump_{px:.1f}", (px, by - 1.85, ZF + 0.72), 0.22, 0.62, col, mats["machinery_blue"], segments=12, axis="X")

    # Insulated Overhead Steam Header routing North into Shed 1 BHS Corrugator
    make_pipe_run(
        "Boiler_SteamHeader_To_Shed1",
        [(bx - 0.6, by, ZF + 4.8), (bx - 0.6, by, ZF + 5.6), (bx - 0.6, 2.2, ZF + 5.6), (bx - 0.6, 2.2, ZF + 4.4)],
        0.16,
        col,
        mats["steam_insulation"],
    )

    # Boiler PLC Control Cabinet + glowing HMI + Status Beacon + Pressure Gauges + Operator Handrail
    make_box("Boiler_PLC_Cabinet", (bx - 4.8, by - 2.35, ZF + 1.05), (1.45, 0.55, 2.10), col, mats["control_panel"], bevel=0.02)
    make_box("Boiler_PLC_HMI", (bx - 4.8, by - 2.64, ZF + 1.52), (0.55, 0.04, 0.38), col, mats["hmi_screen"])
    make_cylinder("Boiler_EStop", (bx - 4.4, by - 2.65, ZF + 1.18), 0.04, 0.05, col, mats["thermax_red"], segments=10, axis="Y")
    make_cylinder("Boiler_AndonPole", (bx - 4.8, by - 2.35, ZF + 2.30), 0.025, 0.42, col, mats["stainless_steel"], segments=10)
    make_cylinder("Boiler_AndonGreen", (bx - 4.8, by - 2.35, ZF + 2.58), 0.06, 0.16, col, mats["beacon_green"], segments=12)
    # Brass pressure gauges along side of boiler drum
    for gx_off in (-2.4, -0.8, 0.8):
        make_cylinder(f"Boiler_Gauge_{gx_off:.1f}", (bx + gx_off, by - 1.42, ZF + 2.85), 0.14, 0.08, col, mats["brass_roller"], segments=14, axis="Y")
        make_cylinder(f"Boiler_GaugeFace_{gx_off:.1f}", (bx + gx_off, by - 1.47, ZF + 2.85), 0.11, 0.02, col, mats["road_white"], segments=14, axis="Y")
    make_handrail_loop("Boiler_SafetyRail", [(bx - 3.6, by - 2.55), (bx + 4.8, by - 2.55)], ZF + 0.44, 1.05, col, mats["safety_yellow"])


def _build_automatic_starch_glue_kitchen(gx, gy, col, mats):
    """
    Fully Automatic Starch Glue Kitchen (ref: mr16rNPwPWw).
    Features elevated steel mezzanine platform with stairs & safety railings, bulk starch silo
    with conical hopper & inclined screw auger, 3 brushed 304 stainless mixing/storage tanks
    with top geared agitators, manifold piping with pumps, and wall-mounted PLC panel.
    """
    mezz_z = ZF + 2.35
    # Mezzanine steel platform + 6 H-columns
    make_box("GlueKitchen_MezzDeck", (gx, gy, mezz_z), (10.6, 5.4, 0.20), col, mats["steel_galv"])
    for cx in (gx - 5.0, gx, gx + 5.0):
        for cy in (gy - 2.45, gy + 2.45):
            make_box(f"GlueKitchen_Col_{cx:.1f}_{cy:.1f}", (cx, cy, ZF + 1.18), (0.18, 0.18, 2.35), col, mats["machinery_blue"])

    # Mezzanine safety handrails + steel access stairs
    make_handrail_loop(
        "GlueKitchen_MezzRail",
        [(gx - 5.2, gy - 2.6), (gx + 5.2, gy - 2.6), (gx + 5.2, gy + 2.6), (gx - 5.2, gy + 2.6)],
        mezz_z + 0.10,
        1.05,
        col,
        mats["safety_yellow"],
        closed=False,
    )
    make_stairs("GlueKitchen_Stairs", (gx - 6.8, gy - 2.0), (gx - 5.2, gy - 2.0), ZF, mezz_z + 0.10, 0.95, col, mats["steel_galv"], mats["safety_yellow"])

    # Bulk Starch Silo (West side) + Conical Hopper + Inclined Stainless Screw Auger
    sx, sy = gx - 4.2, gy + 0.6
    make_cylinder("GlueKitchen_StarchSilo", (sx, sy, ZF + 3.65), 1.15, 3.1, col, mats["stainless_steel"], segments=24)
    make_cone("GlueKitchen_StarchHopper", (sx, sy, ZF + 1.45), 0.26, 1.15, 1.35, col, mats["stainless_steel"], segments=24)
    make_pipe_run(
        "GlueKitchen_ScrewAuger",
        [(sx, sy, ZF + 0.90), (gx - 1.5, gy, mezz_z + 1.85)],
        0.13,
        col,
        mats["stainless_steel"],
    )

    # 3 Brushed Stainless Steel 304 Mixing & Holding Tanks (Primary Carrier, Main Mixer, Storage)
    tank_specs = [
        ("Primary_Carrier_Tank", gx - 1.5, gy, 0.95, 2.25, mezz_z + 0.10),
        ("Main_Starch_Mixer", gx + 1.2, gy, 1.12, 2.55, ZF + 0.15),
        ("Storage_Holding_Tank", gx + 3.8, gy, 1.18, 2.75, ZF + 0.15),
    ]
    for tname, tx, ty, tr, th, tz_bot in tank_specs:
        # Stainless cylindrical tank body + conical top lid + support legs
        make_cylinder(f"Glue_{tname}_Body", (tx, ty, tz_bot + th * 0.5), tr, th, col, mats["stainless_steel"], segments=26)
        make_cone(f"Glue_{tname}_TopCone", (tx, ty, tz_bot + th + 0.18), tr, tr * 0.35, 0.36, col, mats["stainless_steel"], segments=26)
        # Top-mounted geared agitator drive motor
        make_cylinder(f"Glue_{tname}_Gearbox", (tx, ty, tz_bot + th + 0.52), 0.24, 0.36, col, mats["machinery_blue"], segments=14)
        make_cylinder(f"Glue_{tname}_Motor", (tx, ty, tz_bot + th + 0.92), 0.18, 0.45, col, mats["machinery_green"], segments=14)
        # Side sight-glass & inspection hatch
        make_box(f"Glue_{tname}_SightGlass", (tx, ty - tr - 0.03, tz_bot + th * 0.55), (0.14, 0.05, th * 0.55), col, mats["curtain_glass"])

    # Stainless Manifold Piping + Transfer Pumps + Overhead Feed Line to Shed 1 BHS Glue Unit
    make_pipe_run(
        "GlueKitchen_Manifold_1",
        [(gx - 1.5, gy - 0.9, mezz_z + 0.4), (gx + 1.2, gy - 0.9, mezz_z + 0.4), (gx + 1.2, gy - 0.9, ZF + 2.7)],
        0.08,
        col,
        mats["stainless_steel"],
    )
    make_pipe_run(
        "GlueKitchen_Manifold_2",
        [(gx + 1.2, gy + 1.1, ZF + 0.65), (gx + 3.8, gy + 1.1, ZF + 0.65), (gx + 3.8, gy + 1.1, ZF + 2.85)],
        0.08,
        col,
        mats["stainless_steel"],
    )
    make_pipe_run(
        "GlueKitchen_Feed_To_BHS",
        [(gx + 3.8, gy + 1.1, ZF + 0.65), (gx + 3.8, 1.5, ZF + 0.65), (gx + 3.8, 1.5, ZF + 4.8), (89.5, 1.5, ZF + 4.8)],
        0.075,
        col,
        mats["stainless_steel"],
    )
    for px in (gx + 0.2, gx + 2.6):
        make_cylinder(f"GlueKitchen_Pump_{px:.1f}", (px, gy - 1.8, ZF + 0.45), 0.18, 0.52, col, mats["machinery_blue"], segments=12, axis="X")

    # Automatic Starch PLC Touch-Screen Control Cabinet
    make_box("GlueKitchen_PLC", (gx + 5.6, gy - 2.1, ZF + 1.02), (1.15, 0.48, 2.04), col, mats["control_panel"], bevel=0.02)
    make_box("GlueKitchen_HMI", (gx + 5.6, gy - 2.36, ZF + 1.48), (0.50, 0.04, 0.36), col, mats["hmi_screen"])


def build_shed2_interior(cad_data, mats):
    col = get_collection("04_Shed2_Boiler_Reels_Scrap")

    # 1. Thermax Combipac Boiler (CAD anchor: 21.05, -6.09)
    _build_thermax_combipac_boiler(21.0, -6.1, col, mats)

    # 2. Fully Automatic Starch Glue Kitchen (CAD anchor: 39.4, -6.1)
    _build_automatic_starch_glue_kitchen(39.4, -6.1, col, mats)

    # 3. 936-Ton 3-Stack Paper Reel Storage (exact CAD circles)
    reels = cad_data.get("shed2_reels", [])
    if reels:
        _build_shed2_reels_batched(reels, col, mats["kraft_paper"], mats["cast_iron"])

    # 4. Scrap Area, Shredding & Horizontal Hydraulic Baler Machines (exact CAD anchors)
    # Shredder with top feed hopper
    make_box("Shed2_Shredding_Body", (114.6, -11.6, ZF + 0.85), (3.8, 2.4, 1.70), col, mats["machinery_green"], bevel=0.03)
    make_cone("Shed2_Shredding_Hopper", (114.6, -11.6, ZF + 2.25), 0.9, 1.6, 1.15, col, mats["machinery_steel"], segments=4)
    # Twin Auto-Tie Horizontal Balers with hydraulic ram cylinders & feed hoppers
    for idx, bx in enumerate((124.0, 132.5), start=1):
        make_box(f"Shed2_Baler_{idx}_Chamber", (bx, -7.7, ZF + 0.95), (5.2, 2.6, 1.90), col, mats["machinery_blue"], bevel=0.03)
        make_cone(f"Shed2_Baler_{idx}_Hopper", (bx - 0.6, -7.7, ZF + 2.45), 0.95, 1.65, 1.25, col, mats["machinery_yellow"], segments=4)
        make_cylinder(f"Shed2_Baler_{idx}_HydRam", (bx - 3.4, -7.7, ZF + 1.05), 0.24, 2.2, col, mats["stainless_steel"], segments=14, axis="X")
        make_box(f"Shed2_Baler_{idx}_PLC", (bx + 1.6, -9.4, ZF + 0.95), (0.85, 0.45, 1.90), col, mats["control_panel"])

    # Compressed scrap paper bales
    for idx in range(6):
        make_box(f"Shed2_Scrap_Bale_{idx}", (113.0 + (idx % 3) * 1.8, -5.0 - (idx // 3) * 1.6, ZF + 0.7), (1.4, 1.2, 1.4), col, mats["kraft_paper"], bevel=0.03)


# --- Shed 3: Qingdao Saifan Nailless Plywood Crate Machinery (6 YouTube Videos) ---

def _build_saifan_strip_machine(name, x, y, col, mats):
    """SF 3202 / SF 3202M Folded Edge Steel Strip Profile Machine (ref: B5v5jz7VGo4, c5uUxNQPmTg)."""
    # Steel Coil Decoiler Reel on A-Frame Stand (West end)
    make_box(f"{name}_DecoilerBase", (x - 2.4, y, ZF + 0.45), (0.95, 0.95, 0.90), col, mats["saifan_teal"], bevel=0.02)
    make_cylinder(f"{name}_SteelCoil", (x - 2.4, y, ZF + 1.15), 0.52, 0.26, col, mats["steel_galv"], segments=22, axis="Y")
    # Multi-Station Roll Forming Bed (Saifan White/Teal)
    make_box(f"{name}_MainBed", (x, y, ZF + 0.55), (3.4, 1.15, 1.10), col, mats["saifan_white"], bevel=0.03)
    for rx in (-1.2, -0.7, -0.2, 0.3, 0.8, 1.3):
        make_box(f"{name}_RollStand_{rx:.1f}", (x + rx, y, ZF + 1.32), (0.28, 0.86, 0.52), col, mats["saifan_teal"], bevel=0.015)
        make_cylinder(f"{name}_FormRoll_{rx:.1f}", (x + rx, y, ZF + 1.34), 0.11, 0.65, col, mats["machinery_steel"], segments=12, axis="Y")
    # Pneumatic Cutoff Shear Head + Strip Outfeed Trough (East end)
    make_box(f"{name}_ShearHead", (x + 1.95, y, ZF + 1.15), (0.65, 0.95, 1.45), col, mats["machinery_blue"], bevel=0.02)
    make_box(f"{name}_OutfeedTrough", (x + 3.25, y, ZF + 0.92), (2.0, 0.45, 0.14), col, mats["steel_galv"])
    # Operator PLC Stand + Andon Status Light + Safety Guard Frame
    make_box(f"{name}_PLC", (x + 0.6, y - 0.95, ZF + 0.85), (0.65, 0.42, 1.70), col, mats["control_panel"], bevel=0.02)
    make_box(f"{name}_HMI", (x + 0.6, y - 1.17, ZF + 1.35), (0.36, 0.04, 0.26), col, mats["hmi_screen"])
    make_cylinder(f"{name}_BeaconPole", (x + 0.6, y - 0.95, ZF + 1.92), 0.02, 0.44, col, mats["stainless_steel"], segments=10)
    make_cylinder(f"{name}_BeaconLight", (x + 0.6, y - 0.95, ZF + 2.20), 0.05, 0.14, col, mats["beacon_green"], segments=12)
    make_box(f"{name}_SafetyGuard", (x, y - 0.62, ZF + 1.15), (3.1, 0.05, 0.05), col, mats["safety_yellow"])


def _build_saifan_sf3501_box_press(name, x, y, col, mats):
    """SF 3501 Plywood Box Hydraulic Clamping Press (ref: 1mJ61bPtyr8)."""
    # Heavy 4-Column Gantry Press Frame
    make_box(f"{name}_BasePlaten", (x, y, ZF + 0.42), (2.6, 2.1, 0.84), col, mats["saifan_teal"], bevel=0.03)
    make_box(f"{name}_TopBeam", (x, y, ZF + 2.45), (2.7, 2.2, 0.42), col, mats["saifan_white"], bevel=0.03)
    for cx in (-1.15, 1.15):
        for cy in (-0.90, 0.90):
            make_box(f"{name}_Col_{cx:.1f}_{cy:.1f}", (x + cx, y + cy, ZF + 1.55), (0.18, 0.18, 2.10), col, mats["saifan_teal"])
    # Twin Overhead Hydraulic Cylinders + Moving Upper Platen
    for hx in (-0.55, 0.55):
        make_cylinder(f"{name}_HydCyl_{hx:.1f}", (x + hx, y, ZF + 2.95), 0.16, 0.95, col, mats["machinery_blue"], segments=16)
        make_cylinder(f"{name}_HydRod_{hx:.1f}", (x + hx, y, ZF + 2.05), 0.08, 0.75, col, mats["stainless_steel"], segments=14)
    make_box(f"{name}_UpperPlaten", (x, y, ZF + 1.68), (2.1, 1.75, 0.14), col, mats["machinery_steel"])
    # Nailless Plywood Box being clamped inside press
    make_box(f"{name}_PlywoodCrate", (x, y, ZF + 1.22), (1.35, 1.15, 0.76), col, mats["timber_pallet"], bevel=0.01)
    # Infeed/Outfeed Roller Tables
    make_box(f"{name}_InfeedTable", (x - 2.1, y, ZF + 0.78), (1.5, 1.4, 0.12), col, mats["conveyor_roller"])
    make_box(f"{name}_PLC", (x + 1.65, y - 0.85, ZF + 0.88), (0.65, 0.45, 1.75), col, mats["control_panel"])


def _build_saifan_sf3207_chamfer(name, x, y, col, mats):
    """SF 3207 Plywood 45-Degree Chamfer / Edge Milling Machine (ref: K6ocwNj_7R4)."""
    make_box(f"{name}_Bed", (x, y, ZF + 0.48), (3.4, 1.65, 0.96), col, mats["saifan_white"], bevel=0.03)
    make_box(f"{name}_FeedTrack", (x, y, ZF + 1.00), (3.6, 0.85, 0.10), col, mats["machinery_steel"])
    # Dual 45-degree angled milling heads + hold-down pressure bar
    make_box(f"{name}_HoldDownBar", (x, y, ZF + 1.38), (2.8, 0.35, 0.24), col, mats["saifan_teal"])
    for sx in (-0.65, 0.65):
        make_box(f"{name}_MillHead_{sx:.1f}", (x + sx, y - 0.55, ZF + 1.25), (0.52, 0.45, 0.58), col, mats["machinery_blue"], rot_euler=(math.radians(45), 0, 0))
    # Overhead Dust Extraction Hoods
    make_pipe_run(
        f"{name}_DustDuct",
        [(x - 0.65, y - 0.45, ZF + 1.55), (x - 0.65, y - 0.45, ZF + 2.65), (x + 0.65, y - 0.45, ZF + 2.65), (x + 0.65, y - 0.45, ZF + 1.55)],
        0.10,
        col,
        mats["steel_galv"],
    )
    make_box(f"{name}_PLC", (x + 1.85, y - 0.65, ZF + 0.85), (0.62, 0.42, 1.70), col, mats["control_panel"])


def _build_saifan_sf3301_double_hole(name, x, y, col, mats):
    """SF 3301 Plywood Box Double Hole Profile Machine (ref: gBPnYN_Qr2g)."""
    make_box(f"{name}_WorkTable", (x, y, ZF + 0.46), (3.2, 1.75, 0.92), col, mats["saifan_white"], bevel=0.03)
    make_box(f"{name}_GantryBridge", (x, y, ZF + 1.55), (3.0, 0.55, 0.32), col, mats["saifan_teal"], bevel=0.02)
    for gx in (-1.35, 1.35):
        make_box(f"{name}_GantryLeg_{gx:.1f}", (x + gx, y, ZF + 1.22), (0.24, 0.52, 0.72), col, mats["saifan_teal"])
    # Twin vertical pneumatic punching/slotting heads
    for hx in (-0.75, 0.75):
        make_cylinder(f"{name}_PunchCyl_{hx:.1f}", (x + hx, y, ZF + 2.02), 0.14, 0.68, col, mats["machinery_steel"], segments=14)
        make_box(f"{name}_PunchHead_{hx:.1f}", (x + hx, y, ZF + 1.25), (0.36, 0.36, 0.42), col, mats["machinery_blue"])
    make_box(f"{name}_PlywoodSheet", (x, y, ZF + 0.96), (1.8, 1.15, 0.06), col, mats["timber_pallet"])
    make_box(f"{name}_PLC", (x + 1.75, y - 0.75, ZF + 0.85), (0.60, 0.40, 1.70), col, mats["control_panel"])


def _build_saifan_sf3204_double_buckle(name, x, y, col, mats):
    """SF 3204 Plywood Crates Double Buckle Machine (ref: EP19p4wzwRo)."""
    make_box(f"{name}_Base", (x, y, ZF + 0.48), (2.9, 1.65, 0.96), col, mats["saifan_teal"], bevel=0.03)
    make_box(f"{name}_TableTop", (x, y, ZF + 1.00), (2.8, 1.55, 0.10), col, mats["machinery_steel"])
    # Twin vertical buckle-riveting press heads + vibratory feeder bowls on top
    for hx in (-0.72, 0.72):
        make_box(f"{name}_PressCol_{hx:.1f}", (x + hx, y + 0.35, ZF + 1.48), (0.45, 0.55, 0.96), col, mats["saifan_white"], bevel=0.02)
        make_cylinder(f"{name}_FeederBowl_{hx:.1f}", (x + hx, y + 0.35, ZF + 2.15), 0.32, 0.32, col, mats["stainless_steel"], segments=18)
        make_cylinder(f"{name}_RiveterRam_{hx:.1f}", (x + hx, y - 0.10, ZF + 1.38), 0.10, 0.58, col, mats["machinery_blue"], segments=14)
    make_box(f"{name}_PLC", (x + 1.65, y - 0.65, ZF + 0.85), (0.60, 0.40, 1.70), col, mats["control_panel"])


def _build_wood_machine(name, x, y, w, d, h, col, mats, primary_mat="machinery_blue"):
    """Upgraded Wood Master / Planer / Cutter / Panel Saw with steel gantry, dust hood & timber stack."""
    make_box(f"{name}_Base", (x, y, ZF + 0.48), (w, d * 0.82, 0.96), col, mats[primary_mat], bevel=0.03)
    make_box(f"{name}_Table", (x, y, ZF + 1.00), (w * 1.06, d * 0.88, 0.10), col, mats["machinery_steel"])
    make_box(f"{name}_Gantry", (x, y, ZF + h * 0.88), (w * 0.85, 0.45, 0.38), col, mats["bhs_white"], bevel=0.02)
    for gx in (-w * 0.40, w * 0.40):
        make_box(f"{name}_Leg_{gx:.1f}", (x + gx, y, ZF + h * 0.58), (0.20, 0.40, h * 0.62), col, mats[primary_mat])
    make_cone(f"{name}_DustHood", (x, y, ZF + h + 0.38), 0.45, 0.14, 0.48, col, mats["steel_galv"], segments=12)
    make_box(f"{name}_TimberStack", (x, y + d * 0.72, ZF + 0.45), (w * 0.65, 0.95, 0.75), col, mats["timber_pallet"])
    make_box(f"{name}_Panel", (x + w * 0.48, y - d * 0.52, ZF + 0.85), (0.62, 0.40, 1.70), col, mats["control_panel"])


def build_shed3_interior(cad_data, mats):
    col = get_collection("05_Shed3_Metal_Wood_Pallets")

    # 1. Metal Section & Metal WIP Storage (exact CAD anchors from Unit II shed machines.pdf)
    # Cutting 14x6 Hydraulic Guillotine Shear + Drilling 6x3 Radial Drill Press
    make_box("Shed3_Metal_Cutting_14x6_Body", (22.3, -49.2, ZF + 0.85), (6.0, 2.8, 1.70), col, mats["machinery_blue"], bevel=0.03)
    make_box("Shed3_Metal_Cutting_Guard", (22.3, -47.7, ZF + 1.15), (5.4, 0.12, 0.45), col, mats["safety_hazard"])
    make_box("Shed3_Metal_Drilling_Base", (7.5, -48.7, ZF + 0.35), (2.8, 1.8, 0.70), col, mats["cast_iron"])
    make_cylinder("Shed3_Metal_Drilling_Col", (6.5, -48.7, ZF + 1.45), 0.24, 2.1, col, mats["machinery_green"], segments=16)
    make_box("Shed3_Metal_Drilling_Arm", (7.6, -48.7, ZF + 1.95), (2.2, 0.45, 0.42), col, mats["machinery_green"], bevel=0.02)
    make_box("Shed3_Metal_Cutting_Storage_6x6", (12.0, -48.7, ZF + 1.2), (4.0, 3.5, 2.4), col, mats["steel_galv"])
    for idx, tx in enumerate((16.0, 26.0), start=1):
        make_box(f"Shed3_Metal_WIP_Table_{idx}", (tx, -32.0, ZF + 0.48), (7.5, 3.0, 0.16), col, mats["machinery_steel"])
        for lx in (-3.4, 0.0, 3.4):
            for ly in (-1.3, 1.3):
                make_box(f"Shed3_WIP_Leg_{idx}_{lx}_{ly}", (tx + lx, -32.0 + ly, ZF + 0.24), (0.12, 0.12, 0.48), col, mats["steel_frame"])

    # 2. Six Distinct Qingdao Saifan Nailless Plywood Crate Machines (exact CAD coordinates)
    _build_saifan_sf3501_box_press("Shed3_Saifan_SF3501", 112.1, -28.5, col, mats)
    _build_saifan_sf3204_double_buckle("Shed3_Saifan_SF3204", 76.3, -49.7, col, mats)
    _build_saifan_sf3207_chamfer("Shed3_Saifan_SF3207", 83.3, -50.0, col, mats)
    _build_saifan_sf3301_double_hole("Shed3_Saifan_SF3301", 93.4, -49.4, col, mats)
    _build_saifan_strip_machine("Shed3_Saifan_SF3202", 102.5, -49.9, col, mats)
    _build_saifan_strip_machine("Shed3_Saifan_SF3202M", 110.5, -50.1, col, mats)

    # 3. Wooden Pallet Woodworking Machinery (Wood Master 1-3, Cutter, Planer, Panel Saw)
    wood_machines = [
        ("Wood_Master_3", 67.3, -29.2, 4.5, 2.4, 1.85, "machinery_blue"),
        ("Wood_Master_2", 76.8, -29.2, 4.5, 2.4, 1.85, "machinery_blue"),
        ("Wood_Master_1", 86.3, -29.2, 4.5, 2.4, 1.85, "machinery_blue"),
        ("Wood_Cutter", 93.1, -30.3, 3.2, 2.2, 1.60, "machinery_yellow"),
        ("Wood_Planer", 105.6, -28.8, 3.8, 2.2, 1.65, "machinery_green"),
        ("Panel_Saw_Mc", 119.6, -45.2, 4.2, 3.0, 1.55, "machinery_blue"),
    ]
    for wname, wx, wy, ww, wd, wh, wmat in wood_machines:
        _build_wood_machine(f"Shed3_{wname}", wx, wy, ww, wd, wh, col, mats, primary_mat=wmat)

    # 4. Finished Goods Wooden Pallets with slatted deck boards + stringers (batched bmesh)
    bm_pallets = bmesh.new()

    def add_slatted_pallet(px, py, pz, pw, pd, ph):
        for sy in (-pd * 0.42, 0.0, pd * 0.42):
            r = bmesh.ops.create_cube(bm_pallets, size=1.0)
            bmesh.ops.scale(bm_pallets, vec=(pw, 0.12, ph * 0.65), verts=r["verts"])
            bmesh.ops.translate(bm_pallets, verts=r["verts"], vec=(px, py + sy, pz - ph * 0.15))
        for sx in (-pw * 0.38, -pw * 0.13, pw * 0.13, pw * 0.38):
            r = bmesh.ops.create_cube(bm_pallets, size=1.0)
            bmesh.ops.scale(bm_pallets, vec=(pw * 0.18, pd, ph * 0.25), verts=r["verts"])
            bmesh.ops.translate(bm_pallets, verts=r["verts"], vec=(px + sx, py, pz + ph * 0.3))

    # 4.2 x 2.3 m oversized pallets (144 nos zone)
    for ix in range(4):
        for iz in range(6):
            add_slatted_pallet(48.0 + ix * 4.6, -32.5, ZF + 0.12 + iz * 0.24, 4.1, 2.2, 0.18)

    # 1.2 x 1.2 m standard pallets (648 nos zone)
    for ix in range(12):
        for iy in range(2):
            for iz in range(8):
                add_slatted_pallet(46.0 + ix * 1.5, -47.8 - iy * 1.5, ZF + 0.09 + iz * 0.18, 1.2, 1.2, 0.14)

    pmesh = bpy.data.meshes.new("Shed3_FG_Wooden_Pallets")
    bm_pallets.to_mesh(pmesh)
    bm_pallets.free()
    pobj = bpy.data.objects.new("Shed3_FG_Wooden_Pallets", pmesh)
    link_obj(pobj, col)
    assign_mat(pobj, mats["timber_pallet"])
