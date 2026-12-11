#!/bin/bash
# hero sequence for the Solutions page: battery pack at 1920px, 72 frames (runs after the transparent queue)
cd "$(dirname "$0")"
until [ -f LIGHTDONE ]; do sleep 20; done
while tasklist | grep -qi blender; do sleep 10; done
"/c/Program Files/Blender Foundation/Blender 3.6/blender.exe" -b -P build_packaging.py -- --key battery --name battery-hd --count 72 --res 1920 --samples 48 --out renders > log_battery_hd.txt 2>&1
python convert.py >> convert.log 2>&1
echo done > HDDONE
