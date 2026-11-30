# Sudhawadi Industrial Warehouse – Blender 3D Build Suite

Complete CAD-driven Blender Python (`bpy`) reconstruction of the Sudhawadi Industrial Warehouse (Khed, Maharashtra) extracted from `IND_L 1013 138 86_05  2.11.2026.dxf`.

## Files
- `cad_data.json` — Normalized 1:1 meter CAD geometry (site boundary, Sudha River, entrance driveway, Sheds 1–4 polygons, 241 Shed-2 reel centers, and 235 machine/room anchors).
- `extract_cad_to_json.py` — Regenerates `cad_data.json` if needed.
- `materials.py` — PBR material library (concrete, corrugated cladding, roof sheets, skylights, glass curtain wall, steel, kraft paper, timber pallets, Sudha River water, safety markings).
- `mesh_utils.py` — Shared `bmesh` geometry & collection helpers.
- `build_site.py` — Plot pad, compound wall, Sudha River, 12 m internal road, entrance driveway, 15 m green belt, trees, security cabins, Labour Housing (G+6).
- `build_architecture.py` — Sheds 1–4 (`+1.0 m` plinth, `+5.0 m` window band, `+9.5/+12.3/+12.5 m` eaves, `+15.5 m` ridge, portal frames, trusses, skylights, ridge vents, rolling shutters) and Office G+1 (`507.6 sq.m.`).
- `build_shed1_interior.py` — BHS ECO LINE 7-ply corrugator, roll stands, tracks, hydraulic tanks, electrical panels, Rotary 1 & 2, Stitching, Punching, Auto Folder Gluer, Racks 1–20, Quality Lab, Admin Cabins, Mezzanine Canteen.
- `build_shed2_shed3_interior.py` — Boiler + chimney, Glue Kitchen, 936-ton 3-stack reels, Balers/Shredding, Metal Section, Wood Master 1–3, Planer, Panel Saw, Nailless machines, and FG pallets.
- `build_lighting_cameras.py` — Nishita Indian daylight sky, high-bay LED lighting, all 10 required cameras (`Cam_01`–`Cam_10`), and a 2.5-minute walkthrough path (`Cam_Walkthrough_Film`).
- `build_sudhawadi.py` — Master runner script that builds and saves `sudhawadi_warehouse.blend`.

## How to Run in Blender (3.6 or 4.x)
### Option 1: Command Line (Generates `sudhawadi_warehouse.blend`)
```powershell
blender --background --python "d:\IK\Econovous\blender_sudhawadi\build_sudhawadi.py"
```

### Option 2: Blender GUI
1. Open Blender → **Scripting** tab → **Open** `d:\IK\Econovous\blender_sudhawadi\build_sudhawadi.py`.
2. Click **Run Script**.
3. Switch to **Layout** / **Shading** / **Rendered** view and select any camera (`Cam_01_Aerial_Overview` through `Cam_10_Complete_Site_Aerial` or `Cam_Walkthrough_Film`).
