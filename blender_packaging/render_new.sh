#!/bin/bash
# the car-to-battery scene and the fifteen extra packs; carries on where it stopped.   bash render_new.sh a | b
cd "$(dirname "$0")"; B="/c/Program Files/Blender Foundation/Blender 3.6/blender.exe"
if [ "$1" = turn ]; then                                             # slow turns of the resting poses
  for k in cells crate car lift pallet; do n=--night; case $k in car|lift) n=;; esac
    "$B" -b -P ev_story.py -- --count 96 --turn $k --res 1280 --samples 44 --light $n --out renders_hd > log_turn_$k.txt 2>&1; done
elif [ "$1" = a ]; then
  # the scene is one 96-frame move: frames 0-41 play on the light page, 27-95 in the black part (they overlap while one wipes into the other)
  "$B" -b -P ev_story.py -- --count 96 --frames $(seq -s, 0 41) --res 1280 --samples 56 --light --out renders_hd > log_ev.txt 2>&1
  "$B" -b -P ev_story.py -- --count 96 --frames $(seq -s, 27 95) --res 1280 --samples 48 --light --night --out renders_hd > log_ev2.txt 2>&1
  "$B" -b -P families.py -- --key food,ecom,creative,sleeve,beverage --count 36 --res 960 --samples 60 --light --out renders_logo > log_new_a.txt 2>&1
else
  "$B" -b -P families.py -- --key wheels,crank,block,fender,windshield,seat,bumper,skid,fefco,imc --count 36 --res 960 --samples 60 --light --out renders_logo > log_new_b.txt 2>&1
fi
