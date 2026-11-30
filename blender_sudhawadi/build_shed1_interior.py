"""
Shed 1 Detailed Factory Interior Builder (136 x 64 m, floor at Z = 1.05 m).
Upgraded to match real industrial equipment from reference videos & CAD layout:
- BHS 2500 / ECO LINE 7-Ply Corrugator (shaftless roll stands, splicers, 3 single-facers,
  elevated double-deck bridge w/ stairs, double backer, slitter-scorer, cutoff, downstacker)
- YSF-D Automatic Flexo Printer Slotter Die Cutters (modular sliding units + ink buckets)
- NEPTEK Corrugated Board Roller Conveyor Network + Floor-Rail Shuttle Transfer Cars
- Realistic Two-Piece Stitchers, Auto Folder-Gluer, Punching, Racks 1-20, Labs & Admin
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
    add_roller_lane_to_bmesh,
    link_obj,
    assign_mat,
)


ZF = 1.05  # Shed 1 finished floor level (+1.00m plinth + slab)


def _build_pallet_rack(name, x, y, w, d, h, levels, col, mats):
    """Build a multi-tier industrial pallet rack with uprights, diagonal bracing, beams, and box loads."""
    for sx in (-w * 0.48, w * 0.48):
        for sy in (-d * 0.45, d * 0.45):
            make_box(f"{name}_Post_{sx:.1f}_{sy:.1f}", (x + sx, y + sy, ZF + h * 0.5), (0.09, 0.09, h), col, mats["machinery_blue"])
    for lvl in range(1, levels + 1):
        lz = ZF + lvl * (h / (levels + 0.35))
        make_box(f"{name}_BeamF_{lvl}", (x, y - d * 0.45, lz), (w, 0.07, 0.11), col, mats["orange_accent"])
        make_box(f"{name}_BeamB_{lvl}", (x, y + d * 0.45, lz), (w, 0.07, 0.11), col, mats["orange_accent"])
        make_box(f"{name}_Pallet_{lvl}", (x, y, lz + 0.11), (w * 0.90, d * 0.85, 0.12), col, mats["timber_pallet"])
        make_box(f"{name}_Load_{lvl}", (x, y, lz + 0.54), (w * 0.85, d * 0.78, 0.72), col, mats["kraft_paper"], bevel=0.015)


def _build_forklift(name, x, y, rot_z, col, mats):
    """Build a detailed industrial counterbalance forklift with ROPS cage, mast, and rubber tires."""
    make_box(f"{name}_Body", (x, y, ZF + 0.62), (2.1, 1.15, 0.82), col, mats["machinery_yellow"], rot_z=rot_z, bevel=0.04)
    make_box(f"{name}_Counterweight", (x - 0.85, y, ZF + 0.70), (0.58, 1.12, 0.86), col, mats["cast_iron"], rot_z=rot_z, bevel=0.05)
    make_box(f"{name}_CabinRoof", (x - 0.1, y, ZF + 1.98), (1.15, 1.05, 0.07), col, mats["cast_iron"], rot_z=rot_z)
    # 4 ROPS pillars
    for px in (-0.58, 0.38):
        for py in (-0.48, 0.48):
            make_box(f"{name}_ROPS_{px}_{py}", (x + px, y + py, ZF + 1.48), (0.05, 0.05, 1.0), col, mats["cast_iron"], rot_z=rot_z)
    # Mast + forks
    for dy in (-0.46, 0.46):
        make_box(f"{name}_Mast_{dy}", (x + 1.05, y + dy, ZF + 1.38), (0.11, 0.11, 2.45), col, mats["cast_iron"], rot_z=rot_z)
        make_box(f"{name}_Fork_{dy}", (x + 1.65, y + dy * 0.55, ZF + 0.22), (1.15, 0.12, 0.05), col, mats["machinery_steel"], rot_z=rot_z)
    for wx in (-0.70, 0.70):
        for wy in (-0.58, 0.58):
            make_cylinder(f"{name}_Wheel_{wx}_{wy}", (x + wx, y + wy, ZF + 0.28), 0.28, 0.22, col, mats["dark_rubber"], segments=16, axis="Y")
            make_cylinder(f"{name}_Hub_{wx}_{wy}", (x + wx, y + wy, ZF + 0.28), 0.13, 0.24, col, mats["machinery_yellow"], segments=12, axis="Y")


def _build_ysfd_flexo_printer(name, x, y, w, d, h, col, mats, n_colors=4):
    """
    YSF-D Automatic Flexo Printer Slotter Die Cutter (ref: wZb_q51OCaw).
    Features twin floor slide rails, lead-edge vacuum feeder, modular sliding printing units
    with upper anilox/plate rollers, side ink buckets, slotter/die-cutter, overhead bridge & stacker.
    """
    # Twin floor slide rails
    for sy in (-d * 0.46, d * 0.46):
        make_box(f"{name}_SlideRail_{sy:.1f}", (x, y + sy, ZF + 0.03), (w + 1.8, 0.10, 0.06), col, mats["machinery_steel"])

    total_units = n_colors + 2  # Feeder + N print units + Slotter/Die-Cutter
    unit_w = (w * 0.78) / total_units
    start_x = x - w * 0.46

    for i in range(total_units):
        ux = start_x + (i + 0.5) * unit_w
        if i == 0:
            # Lead-Edge Vacuum Feeder Unit
            make_box(f"{name}_FeederBase", (ux, y, ZF + 0.55), (unit_w * 0.92, d * 0.86, 1.10), col, mats["bhs_blue"], bevel=0.03)
            make_box(f"{name}_FeederTable", (ux - unit_w * 0.25, y, ZF + 1.18), (unit_w * 1.15, d * 0.78, 0.12), col, mats["stainless_steel"])
            # Blank corrugated stack waiting at feeder
            make_box(f"{name}_FeedStack", (ux - unit_w * 0.45, y, ZF + 1.55), (unit_w * 0.65, d * 0.62, 0.62), col, mats["kraft_paper"], bevel=0.01)
            # Side alignment guide walls
            for sy in (-d * 0.34, d * 0.34):
                make_box(f"{name}_FeedGuide_{sy:.1f}", (ux - unit_w * 0.25, y + sy, ZF + 1.48), (unit_w * 0.9, 0.05, 0.55), col, mats["bhs_white"])
        else:
            # Modular Sliding Print Unit or Slotter/Die-Cutter (small gap between units)
            is_last = (i == total_units - 1)
            body_mat = mats["bhs_white"] if not is_last else mats["machinery_blue"]
            # Heavy side cast frames
            for sy in (-d * 0.43, d * 0.43):
                make_box(f"{name}_U{i}_Side_{sy:.1f}", (ux, y + sy, ZF + h * 0.52), (unit_w * 0.86, 0.22, h * 1.04), col, body_mat, bevel=0.03)
            # Lower tie housing
            make_box(f"{name}_U{i}_Lower", (ux, y, ZF + 0.48), (unit_w * 0.82, d * 0.76, 0.96), col, mats["bhs_blue"], bevel=0.02)
            # Upper top arch beam
            make_box(f"{name}_U{i}_TopArch", (ux, y, ZF + h * 0.98), (unit_w * 0.82, d * 0.92, 0.22), col, mats["bhs_blue"], bevel=0.02)
            # Print / Anilox / Die-Cut Rollers visible inside unit
            make_cylinder(f"{name}_U{i}_MainRoll", (ux, y, ZF + h * 0.64), 0.22, d * 0.78, col, mats["brass_roller"], segments=18, axis="Y")
            make_cylinder(f"{name}_U{i}_Anilox", (ux + 0.14, y, ZF + h * 0.82), 0.12, d * 0.78, col, mats["stainless_steel"], segments=14, axis="Y")
            # Side ink circulation bucket + pump (for print units)
            if not is_last:
                make_cylinder(f"{name}_U{i}_InkBucket", (ux, y - d * 0.62, ZF + 0.28), 0.20, 0.56, col, mats["stainless_steel"], segments=14)
                make_box(f"{name}_U{i}_InkPump", (ux, y - d * 0.62, ZF + 0.64), (0.18, 0.18, 0.20), col, mats["machinery_blue"])

    # Overhead electrical cable tray spanning all units
    make_box(f"{name}_CableBridge", (x - w * 0.08, y + d * 0.44, ZF + h * 1.18), (w * 0.78, 0.28, 0.14), col, mats["steel_galv"])

    # Rear Vibrating Counter-Ejector & Delivery Stacker
    st_x = x + w * 0.46
    make_box(f"{name}_StackerFrame", (st_x, y, ZF + 0.62), (w * 0.26, d * 0.82, 1.24), col, mats["bhs_white"], bevel=0.02)
    make_box(f"{name}_StackerBelt", (st_x, y, ZF + 1.05), (w * 0.28, d * 0.72, 0.10), col, mats["dark_rubber"])
    make_box(f"{name}_OutStack", (st_x + 0.35, y, ZF + 1.38), (1.05, d * 0.58, 0.56), col, mats["kraft_paper"], bevel=0.01)

    # Operator Main PLC Console + glowing HMI screen + Andon Status Tower + E-Stop
    make_box(f"{name}_PLC", (x - w * 0.15, y - d * 0.78, ZF + 0.90), (0.95, 0.48, 1.80), col, mats["control_panel"], bevel=0.02)
    make_box(f"{name}_HMI", (x - w * 0.15, y - d * 0.78 - 0.25, ZF + 1.42), (0.52, 0.04, 0.36), col, mats["hmi_screen"])
    make_cylinder(f"{name}_EStop", (x - w * 0.15 + 0.30, y - d * 0.78 - 0.26, ZF + 1.12), 0.04, 0.05, col, mats["thermax_red"], segments=12, axis="Y")
    make_cylinder(f"{name}_AndonPole", (x - w * 0.15, y - d * 0.78, ZF + 2.02), 0.025, 0.44, col, mats["stainless_steel"], segments=10)
    make_cylinder(f"{name}_AndonGreen", (x - w * 0.15, y - d * 0.78, ZF + 2.30), 0.055, 0.14, col, mats["beacon_green"], segments=12)
    make_cylinder(f"{name}_AndonAmber", (x - w * 0.15, y - d * 0.78, ZF + 2.44), 0.055, 0.12, col, mats["beacon_amber"], segments=12)


def _build_converting_machine(name, x, y, w, d, h, col, mats, primary_mat="machinery_blue"):
    """Detailed industrial converting / stitching / folder-gluer / die-punch machine."""
    # Heavy welded base & beveled side enclosures
    make_box(f"{name}_Base", (x, y, ZF + h * 0.35), (w, d * 0.88, h * 0.70), col, mats[primary_mat], bevel=0.03)
    for sy in (-d * 0.46, d * 0.46):
        make_box(f"{name}_SideWall_{sy:.1f}", (x, y + sy, ZF + h * 0.56), (w * 0.94, 0.16, h * 0.95), col, mats["bhs_white"], bevel=0.02)
    # Stainless feed deck & twin overhead pressure heads
    make_box(f"{name}_Deck", (x, y, ZF + h * 0.76), (w * 0.92, d * 0.78, 0.10), col, mats["stainless_steel"])
    for tx in (-w * 0.22, w * 0.16):
        make_box(f"{name}_Head_{tx:.1f}", (x + tx, y, ZF + h * 1.06), (w * 0.24, d * 0.84, h * 0.38), col, mats[primary_mat], bevel=0.025)
    # Precision chrome/brass guide rollers
    for rx in (-w * 0.34, -w * 0.08, w * 0.22):
        make_cylinder(f"{name}_Roller_{rx:.1f}", (x + rx, y, ZF + h * 0.88), 0.10, d * 0.88, col, mats["brass_roller"], segments=14, axis="Y")
    # Outfeed roller table + corrugated blank stack
    make_box(f"{name}_Outfeed", (x + w * 0.60, y, ZF + 0.74), (w * 0.30, d * 0.66, 0.12), col, mats["conveyor_roller"])
    make_box(f"{name}_OutStack", (x + w * 0.64, y, ZF + 1.06), (0.95, d * 0.52, 0.52), col, mats["kraft_paper"], bevel=0.01)
    # Drive motor + electrical cabinet + HMI
    make_cylinder(f"{name}_Motor", (x - w * 0.35, y - d * 0.62, ZF + 0.42), 0.24, 0.65, col, mats["machinery_green"], segments=14, axis="X")
    make_box(f"{name}_Panel", (x + w * 0.38, y - d * 0.68, ZF + 0.88), (0.78, 0.44, 1.76), col, mats["control_panel"], bevel=0.02)
    make_box(f"{name}_HMI", (x + w * 0.38, y - d * 0.91, ZF + 1.38), (0.42, 0.04, 0.30), col, mats["hmi_screen"])
    make_box(f"{name}_GuardRail", (x, y - d * 0.74, ZF + 0.92), (w * 0.68, 0.05, 0.05), col, mats["safety_yellow"])


def _build_bhs_eco_line(col, mats):
    """
    BHS 2500 / ECO LINE 7-Ply High-Speed Corrugator (X: 24..132 m, Y: 7..14 m).
    Matches real BHS lines from videos imoPKg-QAEE & dxyZkge2_Yw and CAD Screenshot 4:
    - 8 Shaftless Hydraulic Mill Roll Stands w/ twin clamping arms, dual reels & overhead splicers
    - 3 Single-Facer Modules w/ preheaters, acoustic hoods & steam exhaust ducts
    - Elevated Double-Deck Bridge w/ catwalks, safety railings, 2 access stairs & 3-ply festoon web
    - Triple Preheater + Precision Glue Machine + Long Hot-Plate Double Backer w/ canvas belt
    - Slitter-Scorer + Dual Helical Cutoff + Dual-Level Automatic Downstacker + AC Control Cabin
    """
    y_line = 10.4

    # 1. Eight Shaftless Hydraulic Mill Roll Stands + Automatic Splicers
    stand_xs = [27.5, 34.5, 40.2, 45.8, 58.0, 63.2, 75.5, 81.0]
    for idx, sx in enumerate(stand_xs):
        # Twin recessed floor tracks for paper roll trolleys
        make_box(f"BHS_Track_L_{idx}", (sx - 1.15, y_line, ZF + 0.02), (0.12, 4.8, 0.04), col, mats["machinery_steel"])
        make_box(f"BHS_Track_R_{idx}", (sx + 1.15, y_line, ZF + 0.02), (0.12, 4.8, 0.04), col, mats["machinery_steel"])
        # Central floor plinth & main swivel pedestal
        make_box(f"BHS_StandBase_{idx}", (sx, y_line, ZF + 0.38), (1.35, 2.95, 0.76), col, mats["bhs_blue"], bevel=0.03)
        # Twin clamping arms (left & right holding active + standby reels)
        for side in (-1.28, 1.28):
            make_box(f"BHS_Arm_{idx}_{side:.1f}", (sx, y_line + side, ZF + 1.18), (2.25, 0.24, 0.72), col, mats["bhs_white"], bevel=0.03)
        # Active & standby 2.3 m kraft paper reels mounted on twin arms
        make_cylinder(f"BHS_ReelA_{idx}", (sx - 0.78, y_line, ZF + 1.22), 0.68, 2.28, col, mats["kraft_paper"], segments=24, axis="Y")
        make_cylinder(f"BHS_ReelCoreA_{idx}", (sx - 0.78, y_line, ZF + 1.22), 0.14, 2.36, col, mats["cast_iron"], segments=12, axis="Y")
        make_cylinder(f"BHS_ReelB_{idx}", (sx + 0.78, y_line, ZF + 1.22), 0.62, 2.28, col, mats["kraft_paper"], segments=24, axis="Y")
        # Overhead Automatic Splicer gantry above each roll stand
        for py in (-1.45, 1.45):
            make_box(f"BHS_SplicerPost_{idx}_{py:.1f}", (sx, y_line + py, ZF + 1.95), (0.16, 0.16, 3.85), col, mats["bhs_blue"])
        make_box(f"BHS_SplicerHead_{idx}", (sx, y_line, ZF + 3.05), (1.55, 2.85, 0.48), col, mats["bhs_white"], bevel=0.02)
        make_cylinder(f"BHS_SplicerRoll_{idx}", (sx, y_line, ZF + 2.75), 0.10, 2.45, col, mats["stainless_steel"], segments=12, axis="Y")
        # Hydraulic tank & motor south of stand
        make_box(f"BHS_HydTank_{idx}", (sx, 8.0, ZF + 0.45), (1.05, 0.75, 0.90), col, mats["machinery_yellow"], bevel=0.02)
        make_cylinder(f"BHS_Motor_{idx}", (sx + 0.68, 8.0, ZF + 0.38), 0.20, 0.52, col, mats["machinery_green"], segments=12, axis="X")
        # Electrical control panel + HMI + Status Beacon north of stand
        make_box(f"BHS_ElecPanel_{idx}", (sx, 12.6, ZF + 1.02), (1.15, 0.48, 2.04), col, mats["control_panel"], bevel=0.02)
        make_box(f"BHS_PanelHMI_{idx}", (sx, 12.86, ZF + 1.48), (0.36, 0.04, 0.26), col, mats["hmi_screen"])
        make_cylinder(f"BHS_PanelEStop_{idx}", (sx + 0.32, 12.87, ZF + 1.18), 0.035, 0.05, col, mats["thermax_red"], segments=10, axis="Y")
        if idx % 2 == 0:
            make_cylinder(f"BHS_BeaconPole_{idx}", (sx, 12.6, ZF + 2.24), 0.022, 0.40, col, mats["stainless_steel"], segments=10)
            make_cylinder(f"BHS_BeaconLight_{idx}", (sx, 12.6, ZF + 2.50), 0.055, 0.16, col, mats["beacon_green"], segments=12)

    # 2. Three BHS Single-Facer Modules + Preheater Drums (exact wet-end stations)
    sf_xs = [31.0, 51.8, 69.4]
    for idx, fx in enumerate(sf_xs):
        # Acoustic white/blue BHS Single-Facer enclosure
        make_box(f"BHS_SingleFacer_Base_{idx}", (fx, y_line, ZF + 1.05), (3.4, 3.1, 2.10), col, mats["bhs_blue"], bevel=0.04)
        make_box(f"BHS_SingleFacer_Hood_{idx}", (fx, y_line, ZF + 2.35), (3.1, 2.95, 0.95), col, mats["bhs_white"], bevel=0.04)
        # Observation window on operator side
        make_box(f"BHS_SingleFacer_Glass_{idx}", (fx, y_line + 1.50, ZF + 1.95), (1.6, 0.06, 0.72), col, mats["curtain_glass"])
        # Heated Preheater & Preconditioner steel drums
        make_cylinder(f"BHS_Preheater_{idx}", (fx - 1.95, y_line, ZF + 1.55), 0.44, 2.45, col, mats["stainless_steel"], segments=20, axis="Y")
        make_cylinder(f"BHS_Precond_{idx}", (fx + 1.90, y_line, ZF + 1.65), 0.38, 2.45, col, mats["brass_roller"], segments=20, axis="Y")
        # Stainless steam exhaust hood + vertical duct to roof
        make_cone(f"BHS_SteamHood_{idx}", (fx, y_line, ZF + 3.25), 1.35, 0.45, 0.85, col, mats["stainless_steel"], segments=16)
        make_pipe_run(
            f"BHS_SteamVent_{idx}",
            [(fx, y_line, ZF + 3.65), (fx, y_line, ZF + 6.2), (fx, y_line - 2.0, ZF + 6.2)],
            0.22,
            col,
            mats["steam_insulation"],
        )

    # Vacuum pumps & chillers (CAD anchors)
    for idx, vx in enumerate([37.5, 55.5, 73.5]):
        make_box(f"BHS_VacPump_{idx}", (vx, 12.1, ZF + 0.55), (1.45, 0.92, 1.10), col, mats["machinery_green"], bevel=0.02)
        make_box(f"BHS_Drainage_{idx}", (vx, 10.8, ZF + 0.02), (1.5, 1.2, 0.04), col, mats["steel_galv"])

    # 3. Elevated Double-Deck BHS Overhead Bridge (X: 29..92 m, Z = ZF + 3.55 m)
    bridge_x0, bridge_x1 = 29.0, 92.0
    bridge_len = bridge_x1 - bridge_x0
    bridge_xc = (bridge_x0 + bridge_x1) * 0.5
    bridge_z = ZF + 3.55
    make_box("BHS_Bridge_Deck", (bridge_xc, y_line, bridge_z), (bridge_len, 3.05, 0.22), col, mats["steel_galv"])
    # Support steel H-columns along bridge
    for cx in range(30, 93, 9):
        for cy in (y_line - 1.50, y_line + 1.50):
            make_box(f"BHS_BridgeCol_{cx}_{cy:.1f}", (float(cx), cy, ZF + 1.78), (0.18, 0.18, 3.55), col, mats["bhs_blue"])
    # Safety yellow handrails on both sides of the elevated bridge
    make_handrail_loop("BHS_Bridge_Rail_S", [(bridge_x0, y_line - 1.48), (bridge_x1, y_line - 1.48)], bridge_z + 0.11, 1.05, col, mats["safety_yellow"])
    make_handrail_loop("BHS_Bridge_Rail_N", [(bridge_x0, y_line + 1.48), (bridge_x1, y_line + 1.48)], bridge_z + 0.11, 1.05, col, mats["safety_yellow"])
    # Two industrial steel access staircases up to the overhead bridge
    make_stairs("BHS_Bridge_Stairs_W", (35.0, y_line + 2.8), (39.5, y_line + 1.6), ZF, bridge_z + 0.11, 0.95, col, mats["steel_galv"], mats["safety_yellow"])
    make_stairs("BHS_Bridge_Stairs_E", (80.0, y_line + 2.8), (84.5, y_line + 1.6), ZF, bridge_z + 0.11, 0.95, col, mats["steel_galv"], mats["safety_yellow"])
    # 3-ply festooned Kraft Paper Webs flowing along bridge
    for wz_off in (0.28, 0.56, 0.84):
        make_box(f"BHS_KraftWeb_Bridge_{wz_off:.2f}", (bridge_xc, y_line, bridge_z + wz_off), (bridge_len - 1.5, 2.20, 0.03), col, mats["kraft_paper"])

    # 4. Triple Preheater Tower + Glue Machine + Hot-Plate Double Backer (X: 84..114 m)
    # Triple Preheater stack
    make_box("BHS_TriplePreheater_Frame", (86.2, y_line, ZF + 1.95), (2.6, 3.1, 3.90), col, mats["bhs_blue"], bevel=0.03)
    for dz in (1.15, 2.15, 3.15):
        make_cylinder(f"BHS_TripleDrum_{dz:.1f}", (86.2, y_line, ZF + dz), 0.46, 2.50, col, mats["stainless_steel"], segments=20, axis="Y")
    # Precision Glue Machine
    make_box("BHS_GlueMachine_Body", (90.2, y_line, ZF + 1.45), (3.0, 3.1, 2.90), col, mats["bhs_white"], bevel=0.03)
    make_cylinder("BHS_GlueRoll_Top", (90.2, y_line, ZF + 2.15), 0.24, 2.50, col, mats["stainless_steel"], segments=18, axis="Y")
    make_cylinder("BHS_GlueRoll_Bot", (90.2, y_line, ZF + 1.35), 0.24, 2.50, col, mats["stainless_steel"], segments=18, axis="Y")

    # Long Hot-Plate Double Backer (X: 92.5..113.5 m)
    make_box("BHS_DoubleBacker_HotPlates", (103.0, y_line, ZF + 0.82), (20.8, 3.1, 1.45), col, mats["cast_iron"], bevel=0.02)
    make_box("BHS_DoubleBacker_SideGuard_N", (103.0, y_line + 1.52, ZF + 1.35), (20.8, 0.14, 1.65), col, mats["bhs_white"], bevel=0.02)
    make_box("BHS_DoubleBacker_SideGuard_S", (103.0, y_line - 1.52, ZF + 1.35), (20.8, 0.14, 1.65), col, mats["bhs_white"], bevel=0.02)
    # Overhead Heat-Resistant Canvas Belt + Pressure Rollers
    make_box("BHS_DoubleBacker_CanvasBelt", (103.0, y_line, ZF + 1.98), (20.2, 2.40, 0.42), col, mats["canvas_belt"])
    for rx in range(94, 113, 2):
        make_cylinder(f"BHS_DB_PressRoll_{rx}", (float(rx), y_line, ZF + 1.72), 0.16, 2.55, col, mats["brass_roller"], segments=14, axis="Y")
    # Overhead insulated steam header along entire wet-end & double backer
    make_pipe_run(
        "BHS_Main_Steam_Header",
        [(21.0, 2.0, ZF + 4.4), (21.0, 8.2, ZF + 4.4), (112.0, 8.2, ZF + 4.4)],
        0.16,
        col,
        mats["steam_insulation"],
    )

    # 5. Dry-End: Rotary Shear, Slitter-Scorer, Dual Helical Cutoff & Dual-Level Downstacker (X: 114..132 m)
    # Rotary Shear + Slitter-Scorer (signature BHS white/blue safety enclosure)
    make_box("BHS_SlitterScorer_Base", (117.2, y_line, ZF + 1.15), (4.6, 3.35, 2.30), col, mats["bhs_blue"], bevel=0.04)
    make_box("BHS_SlitterScorer_Top", (117.2, y_line, ZF + 2.55), (4.2, 3.20, 0.85), col, mats["bhs_white"], bevel=0.04)
    make_box("BHS_SlitterScorer_Glass", (117.2, y_line + 1.62, ZF + 2.05), (2.8, 0.06, 0.78), col, mats["curtain_glass"])
    # Dual Helical Cutoff Knife
    make_box("BHS_Cutoff_Body", (122.4, y_line, ZF + 1.30), (4.2, 3.45, 2.60), col, mats["bhs_white"], bevel=0.04)
    make_box("BHS_Cutoff_Trim", (122.4, y_line, ZF + 2.68), (4.3, 3.50, 0.24), col, mats["bhs_blue"])
    make_cylinder("BHS_Cutoff_KnifeDrum", (122.4, y_line, ZF + 1.55), 0.34, 2.60, col, mats["machinery_steel"], segments=18, axis="Y")
    # Dual-Level Automatic Downstacker (upper + lower stacker conveyors)
    make_box("BHS_Downstacker_Frame", (128.2, y_line, ZF + 1.45), (6.4, 3.25, 2.90), col, mats["bhs_blue"], bevel=0.03)
    make_box("BHS_Downstacker_UpperBelt", (127.8, y_line, ZF + 2.35), (5.8, 2.45, 0.18), col, mats["dark_rubber"])
    make_box("BHS_Downstacker_LowerBelt", (127.8, y_line, ZF + 1.10), (5.8, 2.45, 0.18), col, mats["dark_rubber"])
    make_box("BHS_BackStop", (132.0, y_line, ZF + 1.10), (1.1, 3.0, 2.20), col, mats["safety_hazard"])
    # Finished 7-ply board stacks emerging from downstacker
    for bx in (127.6, 130.1):
        make_box(f"BHS_FinishedStack_{bx:.1f}", (bx, y_line, ZF + 0.85), (1.85, 2.25, 1.45), col, mats["kraft_paper"], bevel=0.015)

    # 6. Overhead Corrugator Display & Central AC Control Room
    make_box("BHS_Corrugator_Display", (89.3, 15.0, ZF + 2.2), (2.8, 0.45, 1.65), col, mats["control_panel"], bevel=0.02)
    make_box("BHS_Corrugator_LED", (89.3, 14.76, ZF + 2.2), (2.4, 0.04, 1.25), col, mats["hmi_screen"])
    make_box("BHS_Central_ControlRoom", (120.8, 15.4, ZF + 1.6), (6.2, 3.4, 3.2), col, mats["concrete_wall"])
    make_box("BHS_ControlRoom_Glass", (120.8, 13.68, ZF + 1.85), (5.4, 0.10, 1.85), col, mats["curtain_glass"])
    make_box("BHS_ControlRoom_Desk", (120.8, 14.5, ZF + 0.45), (4.2, 0.9, 0.9), col, mats["control_panel"])
    for mx in (119.6, 120.8, 122.0):
        make_box(f"BHS_SCADA_Mon_{mx:.1f}", (mx, 14.3, ZF + 1.22), (0.75, 0.06, 0.48), col, mats["hmi_screen"])


def _build_neptek_conveyor_network(col, mats):
    """
    NEPTEK Corrugated Board Roller Conveyor Network + Floor-Rail Transfer Cars (ref: BeBEZDM2yOY).
    Matches the brown multi-lane roller conveyor blocks in CAD Screenshot 1 & warehouse_interiors.pdf.
    All conveyor frames, rollers, and board stacks are batched into 3 clean meshes for high performance.
    """
    bm_frame = bmesh.new()
    bm_rollers = bmesh.new()
    bm_stacks = bmesh.new()
    conv_z = ZF + 0.62  # Standard NEPTEK roller bed height

    def _add_stack(sx, sy, sw, sd, sh):
        r = bmesh.ops.create_cube(bm_stacks, size=1.0)
        bmesh.ops.scale(bm_stacks, vec=(sw, sd, sh), verts=r["verts"])
        bmesh.ops.translate(bm_stacks, verts=r["verts"], vec=(sx, sy, conv_z + 0.04 + sh * 0.5))

    # 1. East Main WIP Storage Bank (X: 103..118 m, Y: 29..59 m — 12 parallel roller lanes)
    for idx in range(12):
        ly = 30.2 + idx * 2.45
        add_roller_lane_to_bmesh(bm_frame, bm_rollers, 103.5, ly, 118.2, ly, ZF, conv_z, 1.95, roller_pitch=0.26)
        # Place realistic staggered stacks of corrugated sheets on lanes
        for ox in (106.2, 110.8, 115.2):
            if (idx + int(ox)) % 3 != 0:
                _add_stack(ox, ly, 2.2, 1.65, 0.95 + (idx % 3) * 0.22)

    # 2. North-West Stitching Buffer Bank (X: 41..56 m, Y: 43..59 m — 7 parallel lanes)
    for idx in range(7):
        ly = 43.8 + idx * 2.42
        add_roller_lane_to_bmesh(bm_frame, bm_rollers, 41.2, ly, 56.0, ly, ZF, conv_z, 1.90, roller_pitch=0.26)
        for ox in (44.0, 48.8, 53.2):
            if (idx + int(ox)) % 2 == 0:
                _add_stack(ox, ly, 2.1, 1.60, 0.85 + (idx % 2) * 0.30)

    # 3. West Outfeed Lanes beside Two-Piece Stitchers (X: 30.5..35.5 m, Y: 43..59 m)
    for idx in range(6):
        ly = 44.2 + idx * 2.55
        add_roller_lane_to_bmesh(bm_frame, bm_rollers, 30.5, ly, 35.8, ly, ZF, conv_z, 1.85, roller_pitch=0.28)
        _add_stack(33.1, ly, 1.8, 1.50, 0.90)

    # 4. Printing Infeed & Outfeed Lanes (flanking Existing_Printing at X=84.6, Y=57.2)
    for ly in (54.8, 57.6):
        add_roller_lane_to_bmesh(bm_frame, bm_rollers, 60.5, ly, 76.5, ly, ZF, conv_z, 1.90, roller_pitch=0.26)
        add_roller_lane_to_bmesh(bm_frame, bm_rollers, 91.5, ly, 100.2, ly, ZF, conv_z, 1.90, roller_pitch=0.26)
        _add_stack(65.0, ly, 2.2, 1.60, 0.95)
        _add_stack(72.5, ly, 2.2, 1.60, 1.10)
        _add_stack(95.8, ly, 2.2, 1.60, 0.95)

    # 5. Mid-Bay Transfer Lanes (feeding central printing/converting zone, Y: 46..50)
    for ly in (46.2, 49.0):
        add_roller_lane_to_bmesh(bm_frame, bm_rollers, 60.5, ly, 71.0, ly, ZF, conv_z, 1.85, roller_pitch=0.26)
        add_roller_lane_to_bmesh(bm_frame, bm_rollers, 88.5, ly, 100.2, ly, ZF, conv_z, 1.85, roller_pitch=0.26)
        _add_stack(65.5, ly, 2.1, 1.55, 0.90)
        _add_stack(94.2, ly, 2.1, 1.55, 1.00)

    # 6. BHS Dry-End Outfeed Conveyor turning North into East WIP Bank
    add_roller_lane_to_bmesh(bm_frame, bm_rollers, 126.5, 12.2, 126.5, 29.0, ZF, conv_z, 2.20, roller_pitch=0.26)
    _add_stack(126.5, 18.0, 1.9, 2.1, 1.15)
    _add_stack(126.5, 24.0, 1.9, 2.1, 1.15)

    # Finalize batched NEPTEK meshes
    for mname, bm, mat in (
        ("NEPTEK_Conveyor_Frames", bm_frame, mats["machinery_blue"]),
        ("NEPTEK_Conveyor_Rollers", bm_rollers, mats["conveyor_roller"]),
        ("NEPTEK_Board_Stacks", bm_stacks, mats["kraft_paper"]),
    ):
        mesh = bpy.data.meshes.new(mname)
        bm.to_mesh(mesh)
        bm.free()
        obj = bpy.data.objects.new(mname, mesh)
        link_obj(obj, col)
        assign_mat(obj, mat)

    # 7. Floor-Rail Shuttle Transfer Cars (moving stacks across aisles — ref BeBEZDM2yOY)
    shuttle_tracks = [
        ("Shuttle_West", 38.4, 42.5, 60.0, [47.5, 55.2]),
        ("Shuttle_Mid", 58.2, 42.5, 60.0, [50.8]),
        ("Shuttle_East", 101.8, 28.5, 60.0, [36.5, 51.0]),
        ("Shuttle_FarEast", 120.2, 28.5, 60.0, [42.0]),
    ]
    for sname, sx, y0, y1, car_ys in shuttle_tracks:
        yc = (y0 + y1) * 0.5
        L = y1 - y0
        for dx in (-0.95, 0.95):
            make_box(f"{sname}_Rail_{dx:.1f}", (sx + dx, yc, ZF + 0.02), (0.09, L, 0.04), col, mats["machinery_steel"])
        for idx, cy in enumerate(car_ys):
            # Powered shuttle car chassis with hazard-striped bumpers + top rollers + live board stack
            make_box(f"{sname}_Car_{idx}_Body", (sx, cy, ZF + 0.34), (2.4, 2.5, 0.42), col, mats["machinery_yellow"], bevel=0.03)
            make_box(f"{sname}_Car_{idx}_BumperN", (sx, cy + 1.28, ZF + 0.28), (2.4, 0.12, 0.28), col, mats["safety_hazard"])
            make_box(f"{sname}_Car_{idx}_BumperS", (sx, cy - 1.28, ZF + 0.28), (2.4, 0.12, 0.28), col, mats["safety_hazard"])
            make_box(f"{sname}_Car_{idx}_RollDeck", (sx, cy, ZF + 0.60), (2.25, 2.25, 0.10), col, mats["conveyor_roller"])
            make_box(f"{sname}_Car_{idx}_Stack", (sx, cy, ZF + 1.15), (1.95, 1.85, 1.00), col, mats["kraft_paper"], bevel=0.015)


def build_shed1_interior(cad_data, mats):
    col = get_collection("03_Shed1_Interior_Machinery")

    # 1. BHS 2500 / ECO LINE 7-Ply Corrugator
    _build_bhs_eco_line(col, mats)

    # 2. YSF-D Automatic Flexo Printer Slotter Die Cutters (ref: wZb_q51OCaw)
    _build_ysfd_flexo_printer("Existing_Printing_YSFD", 84.0, 56.2, 11.2, 3.6, 2.2, col, mats, n_colors=4)
    _build_ysfd_flexo_printer("Rotary_Printing_1_YSFD", 74.5, 29.4, 8.6, 3.3, 2.1, col, mats, n_colors=3)
    _build_ysfd_flexo_printer("Rotary_Printing_2_YSFD", 64.2, 29.4, 8.6, 3.3, 2.1, col, mats, n_colors=3)

    # 3. NEPTEK Corrugated Board Roller Conveyor Network & Shuttle Transfer Cars
    _build_neptek_conveyor_network(col, mats)

    # 4. Converting, Stitching, Folder-Gluer & Punching Machines (exact CAD coordinates)
    machines = [
        ("TwoPiece_Stitching_1", 34.8, 45.3, 5.2, 3.2, 1.9, "machinery_blue"),
        ("TwoPiece_Stitching_2", 34.8, 56.2, 5.2, 3.2, 1.9, "machinery_blue"),
        ("Existing_TwoPly_Mc", 96.7, 25.8, 10.2, 3.1, 2.0, "machinery_steel"),
        ("Auto_Folder_Gluer", 51.2, 34.8, 8.0, 3.0, 1.8, "bhs_blue"),
        ("Up_And_Down_Conveyor", 43.8, 34.7, 4.5, 2.2, 1.2, "machinery_yellow"),
        ("Manual_Stitcher_1", 56.3, 29.8, 2.6, 1.8, 1.5, "machinery_green"),
        ("Manual_Stitcher_2", 56.3, 34.6, 2.6, 1.8, 1.5, "machinery_green"),
        ("Manual_Stitcher_3", 56.3, 24.7, 2.6, 1.8, 1.5, "machinery_green"),
        ("New_Mc_Punching", 43.3, 26.4, 4.2, 2.8, 2.0, "machinery_blue"),
        ("Eccentric_Punching", 50.4, 26.0, 3.8, 2.6, 2.1, "machinery_yellow"),
        ("Manual_Die_Punch", 64.7, 24.7, 3.6, 2.4, 1.8, "machinery_green"),
        ("Pasting_1", 74.3, 24.2, 4.0, 2.4, 1.5, "machinery_steel"),
        ("Strapping_Mc", 27.7, 47.6, 2.5, 2.0, 1.6, "machinery_yellow"),
        ("Aoke_Sample_Maker", 133.6, 39.2, 3.0, 2.2, 1.2, "machinery_blue"),
        ("Shaker_Mc", 133.2, 49.7, 2.4, 1.8, 1.4, "machinery_steel"),
    ]
    for name, mx, my, mw, md, mh, pmat in machines:
        _build_converting_machine(name, mx, my, mw, md, mh, col, mats, primary_mat=pmat)

    # 5. Storage Racks 1-20 & Casset 1-5 (exact CAD coordinates)
    for idx, ry in enumerate([59.4, 56.3, 53.4, 50.4, 47.6, 44.3, 41.4], start=1):
        _build_pallet_rack(f"Rack_{idx:02d}", 24.75, ry, 2.6, 1.4, 4.4, 3, col, mats)
    for idx, rx in enumerate([30.0, 32.9, 35.8], start=8):
        _build_pallet_rack(f"Rack_{idx:02d}", rx, 36.4, 2.5, 1.4, 4.4, 3, col, mats)
    for idx, rx in enumerate([35.9, 32.8, 29.0, 26.0, 21.0, 18.0], start=11):
        _build_pallet_rack(f"Rack_{idx:02d}", rx, 32.05, 2.5, 1.4, 4.4, 3, col, mats)
    for idx, ry in enumerate([30.5, 29.6, 26.6, 23.6], start=17):
        _build_pallet_rack(f"Rack_{idx:02d}", 20.8, ry, 1.6, 2.4, 4.4, 3, col, mats)
    for idx, cx in enumerate([34.7, 32.2, 29.8, 27.3, 24.8], start=1):
        _build_pallet_rack(f"Casset_{idx}", cx, 26.5, 2.0, 1.5, 3.6, 2, col, mats)

    # 6. Ancillary Rooms, Labs & Mezzanine Offices
    rooms = [
        ("Quality_Lab", 128.3, 52.9, 8.0, 5.5, 3.2),
        ("Engineering_Store", 129.0, 60.6, 7.5, 4.5, 3.2),
        ("LT_Panel_Room", 133.5, 29.2, 4.5, 5.5, 3.4),
        ("Compressor_Room", 133.5, 37.4, 4.5, 5.0, 3.4),
        ("UPS_500KVA_Room", 133.5, 46.4, 4.5, 4.0, 3.2),
        ("Ink_Storage_Consumables", 96.4, 34.2, 11.0, 6.0, 3.4),
        ("Maintenance_Office", 75.1, 35.2, 5.5, 4.0, 3.2),
        ("Prdn_Meeting_Room", 65.6, 35.6, 6.0, 4.0, 3.2),
        ("PPC_Office", 81.6, 34.7, 4.5, 3.5, 3.2),
        ("Despatch_Inward_Office", 14.0, 15.0, 5.0, 4.0, 3.2),
    ]
    for rname, rx, ry, rw, rd, rh in rooms:
        make_box(f"Shed1_{rname}_Walls", (rx, ry, ZF + rh * 0.5), (rw, rd, rh), col, mats["concrete_wall"])
        make_box(f"Shed1_{rname}_Glass", (rx, ry - rd * 0.5 - 0.02, ZF + rh * 0.55), (rw * 0.7, 0.08, 1.4), col, mats["curtain_glass"])
        make_box(f"Shed1_{rname}_HeaderStripe", (rx, ry - rd * 0.5 - 0.04, ZF + rh - 0.25), (rw, 0.04, 0.35), col, mats["econovus_green"])

    # West Bay Admin Cabins
    for cname, cy in [
        ("CEO_Cabin", 28.3), ("Director_1", 32.2), ("Exec_Director", 36.1),
        ("Director_2", 39.8), ("Conference_Room", 46.6), ("Pantry", 54.1), ("Reception_MD", 59.8)
    ]:
        make_box(f"Shed1_Admin_{cname}", (8.0, cy, ZF + 1.6), (11.0, 3.6, 3.2), col, mats["concrete_wall"])
        make_box(f"Shed1_Admin_{cname}_Glass", (13.52, cy, ZF + 1.7), (0.08, 2.8, 1.6), col, mats["curtain_glass"])

    # Mezzanine Canteen Slabs (+4.2m) with safety railings
    make_box("Shed1_Mezzanine_Canteen", (128.0, 37.0, ZF + 4.2), (12.0, 14.0, 0.25), col, mats["concrete_floor"])
    make_handrail_loop("Shed1_Mezz_Rail_E", [(122.1, 30.1), (122.1, 43.9)], ZF + 4.33, 1.05, col, mats["safety_yellow"])
    make_box("Shed1_Mezzanine_StaffCanteen", (60.0, 61.5, ZF + 4.2), (16.0, 4.5, 0.25), col, mats["concrete_floor"])
    make_handrail_loop("Shed1_Mezz_Rail_N", [(52.1, 59.3), (67.9, 59.3)], ZF + 4.33, 1.05, col, mats["safety_yellow"])

    # 7. Floor Safety Walkway & Logistics Corridor Markings + Forklifts
    make_box("Shed1_Safety_Corridor_EW", (68.0, 20.0, ZF + 0.01), (124.0, 0.20, 0.01), col, mats["safety_yellow"])
    make_box("Shed1_Safety_Corridor_EW2", (68.0, 22.5, ZF + 0.01), (124.0, 0.20, 0.01), col, mats["safety_yellow"])
    make_box("Shed1_Pedestrian_Walkway", (76.0, 61.2, ZF + 0.01), (90.0, 1.4, 0.01), col, mats["safety_blue"])
    _build_forklift("Forklift_S1_West", 18.0, 18.5, 0.0, col, mats)
    _build_forklift("Forklift_S1_Mid", 68.0, 19.2, 0.15, col, mats)
    _build_forklift("Forklift_S1_East", 112.0, 20.8, math.pi, col, mats)
