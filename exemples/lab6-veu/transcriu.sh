#!/usr/bin/env bash
# Fa una veu sintètica en català, hi afegeix soroll i ho transcriu tot en aquest equip.
#   VEUS=carpeta-de-piper MODEL=ggml-base.bin ./transcriu.sh carpeta-de-sortida
set -euo pipefail

aqui=$(cd "$(dirname "$0")" && pwd)
sortida=${1:?"Falta la carpeta de sortida"}
: "${VEUS:?Falta VEUS: la carpeta de Piper}" "${MODEL:?Falta MODEL: el fitxer ggml de Whisper}"
mkdir -p "$sortida"

"$VEUS/bin/python" -m piper --data-dir "$VEUS" -m "${VEU:-ca_ES-upc_ona-medium}" -f "$sortida/veu.wav" -- "$(cat "$aqui/text.txt")"
# Whisper vol 16 kHz i un sol canal.
ffmpeg -v error -y -i "$sortida/veu.wav" -ar 16000 -ac 1 "$sortida/net.wav"
# El mateix àudio amb soroll de fons, com en una sala de servidors.
ffmpeg -v error -y -i "$sortida/net.wav" -filter_complex \
  "anoisesrc=color=pink:amplitude=${SOROLL:-0.15}:sample_rate=16000:seed=7[s];[0:a][s]amix=inputs=2:duration=first:normalize=0" \
  -ar 16000 -ac 1 "$sortida/soroll.wav"

for so in net soroll; do
  whisper-cli -m "$MODEL" -l ca -nt -np -otxt -of "$sortida/$so" "$sortida/$so.wav" > /dev/null
  echo "== $so"
  python3 "$aqui/mesura.py" "$aqui/text.txt" "$sortida/$so.txt" --claus "$aqui/claus.txt" || true
done
