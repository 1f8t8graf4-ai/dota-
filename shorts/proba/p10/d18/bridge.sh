#!/bin/bash
# Кадры моста для v18: d18/bridge.sh <папка P10A> [id …] — рендерит кадры d16 на время каждого кадра v18 (±0,4 с под переходы).
cd "$(dirname "$0")/.."; OUT="$1"; shift; IDS="$*"
[ -z "$IDS" ] && IDS=$(node -e "global.window={};require('./d18/bridge.js');console.log(Object.keys(window.BR18).join(' '))")
for id in $IDS; do
  T=$(node -e "global.window={};require('./d18/plan.js');const s=window.PLAN18.shots.find(s=>s.id==='$id');const a=[];for(let i=Math.max(0,Math.round((s.a-.4)*30));i<=Math.round((s.b+.4)*30);i++)a.push((i/30).toFixed(4));console.log(a.join(','))")
  QF=$(node -e "global.window={};require('./d18/bridge.js');console.log(window.BR18['$id'][3]||'')")
  rm -rf "$OUT/br/$id"; mkdir -p "$OUT/br/$id"; QX="$QF&id=$id" node render.mjs d18x - "$OUT/br/$id" shots "$T" | tail -1
done
