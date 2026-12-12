"""Live progress of the part-family render (families.py). Only reads the output folders; safe to close at any time."""
import os, sys, time
sys.stdout.reconfigure(encoding="utf-8"); os.system("")
HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "renders_logo")
SOL = [("battery", "Battery"), ("heavy", "Heavy duty"), ("returnable", "Returnable"), ("design", "Design"), ("expendable", "Expendable"), ("ckd", "CKD vehicle"), ("onsite", "Onsite")]
PACKS = [("torque", "Torque converter"), ("door", "Door panels"), ("engine", "Engine"), ("body", "Vehicle body"), ("axle", "Axles"), ("bike", "Motorcycle")]
HD = os.path.join(os.path.dirname(HERE), "renders_hd")
NEW = [("wheels", "Alloy wheels"), ("crank", "Crankshafts"), ("block", "Engine blocks"), ("fender", "Fenders"), ("windshield", "Windshield"), ("seat", "Seat"), ("bumper", "Bumpers"), ("skid", "Metal skid"), ("fefco", "FEFCO cartons"), ("imc", "Master cartons"), ("beverage", "Beverages"), ("sleeve", "Consumer goods"), ("creative", "Printed cartons"), ("ecom", "E-commerce"), ("food", "Ready-to-pack food")]
ROWS = [(os.path.join(HD, "evstory-light"), "Car, light part", 42), (os.path.join(HD, "evstory-night"), "Battery, black part", 69)] + [(os.path.join(HD, f"evturn-{k}"), "Turn: " + k, 41) for k in ("car", "lift", "cells", "pallet", "crate")] + [(os.path.join(HERE, f"fam-{k}-light"), n, 36) for k, n in NEW]
TOTAL = sum(r[2] for r in ROWS)

def frames(d):
    return [os.path.getmtime(os.path.join(d, f)) for f in os.listdir(d) if f.startswith("f_")] if os.path.isdir(d) else []

def bar(n, t, w):
    f = round(w * n / t); return "\033[92m" + "█" * f + "\033[90m" + "░" * (w - f) + "\033[0m"

first = True
while True:
    got = {d: frames(d) for d, _, _ in ROWS}; done = sum(map(len, got.values())); times = sorted(t for v in got.values() for t in v)
    recent = times[-12:]; per = (recent[-1] - recent[0]) / (len(recent) - 1) if len(recent) > 1 else 0
    left = max(0, (TOTAL - done) * per); idle = time.time() - times[-1] if times else 0
    out = ["", "  Econovus 3D packs", ""]
    for d, name, N in ROWS: n = len(got[d]); out.append(f"  {name:<20}{bar(n, N, 30)} {n:>2}/{N}{'  done' if n >= N else ''}")
    out += ["", f"  {'Total':<20}{bar(done, TOTAL, 30)} {done}/{TOTAL}  {100 * done // TOTAL}%"]
    if done >= TOTAL: out.append("  Finished.")
    elif idle > 180: out.append(f"  No new frame for {int(idle // 60)} min. The render may have stopped.")
    else: out.append(f"  About {round(left / 60)} min left, finishing around {time.strftime('%H:%M', time.localtime(time.time() + left))}")
    if not first: sys.stdout.write(f"\033[{len(out)}A")
    print("\n".join("\033[2K" + l for l in out), flush=True); first = False
    if done >= TOTAL: break
    time.sleep(3)
