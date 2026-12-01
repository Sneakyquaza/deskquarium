#!/bin/bash
# futuriste_assets.sh [clé…] : sprites de la rareté Futuriste (v0.22, métal + néon) :
# image IA retenue (out/brouillons/ia/futuriste/, prompts futuriste.tsv, recette famille.md)
# → tools/pixeliser.py (--yeux aucun) → tools/neon_marquer.py (yeux 254, cœur lumineux 253 :
# le jeu pose UNE lueur au barycentre des pixels 253) → tools/yeux_affiner.py
# → assets/especes/<clé>.png.
cd "$(dirname "$0")/.."
IA=out/brouillons/ia/futuriste
T=$(mktemp -d)
while IFS='|' read -r cle img fond opts; do
  [ -z "$cle" ] && continue
  [ -n "$1" ] && ! [[ " $* " == *" $cle "* ]] && continue
  echo "== $cle ($img)"
  python3 tools/pixeliser.py "$IA/$img.png" "$T/$cle.png" --fond "$fond" --yeux aucun | tail -1
  # shellcheck disable=SC2086
  eval python3 tools/neon_marquer.py "$T/$cle.png" "assets/especes/$cle.png" $opts | tail -1
  python3 tools/yeux_affiner.py "assets/especes/$cle.png" --ecrire
done <<'LISTE'
requin_drone|requin_drone_metal_b|vert|--lumieres 34,36,5
micro_drone|micro_drone_b|vert|--lumieres '5,10,4;5,19,4'
globe_reacteur|globe_reacteur_a|magenta|--accents lime --max 60
crabe_titane|crabe_titane_a|vert|--vue face --lumieres 46,37,9
meduse_plasma|meduse_plasma_a|vert|--yeux aucun --vmin 0.4 --lumieres 76,21,15
raie_mecha|raie_mecha_a|vert|--yeux '254,101,4;255,142,4' --lumieres 183,121,9
serpent_cable|serpent_cable_a|magenta|--accents ambre --yeux 333,25,4
baleine_forge|baleine_forge_b|vert|--lumieres 235,91,11
LISTE
