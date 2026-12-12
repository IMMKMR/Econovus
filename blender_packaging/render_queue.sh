#!/bin/bash
# Renders whatever frames are missing and puts each finished set into the site. Safe to stop and start again.
#   bash render_queue.sh packs   six automotive part packs, then the solutions in the dark studio
#   bash render_queue.sh light   the seven solutions for the light sections
cd "$(dirname "$0")"
B="/c/Program Files/Blender Foundation/Blender 3.6/blender.exe"
if [ "$1" = packs ]; then
  "$B" -b -P families.py -- --key all --count 36 --res 960 --samples 64 --light --out renders_logo > log_families.txt 2>&1
  python convert_families.py renders_logo
elif [ "$1" = dark ]; then
  "$B" -b -P solutions_hd.py -- --key all --count 48 --res 1280 --samples 32 --out renders_hd > log_hd_dark.txt 2>&1
  python convert_solutions.py dark
else
  "$B" -b -P solutions_hd.py -- --key all --count 48 --res 1152 --samples 56 --light --out renders_hd > log_hd_light.txt 2>&1
  python convert_solutions.py light
fi
