#!/bin/bash
# waits for the running renders, then puts every finished set into the site. Safe to run again:  bash finish_new.sh
cd "$(dirname "$0")"
PACKS="bumper ecom food creative skid sleeve beverage fefco imc"; TURNS="cells crate car lift pallet"
for k in $PACKS; do for i in $(seq 1 900); do [ "$(ls renders_logo/fam-$k-light 2>/dev/null | grep -c png)" -ge 36 ] && break; sleep 8; done; sleep 2; python convert_new.py renders_logo 36 fam-$k-light; done
for k in $TURNS; do for i in $(seq 1 900); do [ "$(ls renders_hd/evturn-$k 2>/dev/null | grep -c png)" -ge 41 ] && break; sleep 8; done; sleep 2; python convert_new.py renders_hd 41 evturn-$k; done
cd ../website-v2 && npx vite build 2>&1 | tail -1
