#!/bin/bash
cd "$(dirname "$0")"
B="/c/Program Files/Blender Foundation/Blender 3.6/blender.exe"
for k in heavy returnable design expendable ckd onsite board container pallets; do
  "$B" -b -P build_packaging.py -- --key $k --count 48 --res 1280 --samples 40 --out renders > "log_$k.txt" 2>&1
  python convert.py >> convert.log 2>&1
done
echo done > ALLDONE
