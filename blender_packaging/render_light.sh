#!/bin/bash
cd "$(dirname "$0")"
# wait for the fold/pallets light renders already running
until [ "$(ls renders_light/pallets-light 2>/dev/null | wc -l)" -ge 48 ]; do sleep 20; done
while tasklist | grep -qi blender; do sleep 10; done
B="/c/Program Files/Blender Foundation/Blender 3.6/blender.exe"
for k in battery heavy returnable design expendable ckd onsite board container; do
  "$B" -b -P build_packaging.py -- --key $k --light --name $k-light --count 48 --res 1280 --samples 40 --out renders_light > "log_light_$k.txt" 2>&1
  python convert.py >> convert.log 2>&1
done
echo done > LIGHTDONE
