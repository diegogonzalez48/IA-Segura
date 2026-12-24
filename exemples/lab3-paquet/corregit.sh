#!/bin/bash
# corregit.sh ORIGEN DESTÍ — arxiva els *.log d'ORIGEN a DESTÍ, comprova la còpia i aparta els originals.
# No esborra res: això ho fa una persona, quan ha comprovat que la còpia es pot restaurar.
set -euo pipefail
umask 077
export PATH=/usr/sbin:/usr/bin

(($# == 2)) || { echo "Ús: ${0##*/} ORIGEN DESTÍ" >&2; exit 2; }
origen=$(realpath -e -- "$1")
desti=$(realpath -e -- "$2")
[[ -d $origen && $origen != / ]] || { echo "Origen no vàlid" >&2; exit 2; }
[[ -d $desti && $desti/ != "$origen"/* ]] || { echo "El destí no pot ser dins de l'origen" >&2; exit 2; }

shopt -s nullglob
cd -- "$origen"
fitxers=()
for f in ./*.log; do [[ -f $f && ! -L $f ]] && fitxers+=("$f"); done
((${#fitxers[@]})) || { echo "No hi ha res per arxivar"; exit 0; }

# L'espai es comprova amb df: tar no té cap opció per fer-ho.
cal=$(du -ck -- "${fitxers[@]}" | awk 'END {print $1}')
hi_ha=$(df -Pk -- "$desti" | awk 'NR == 2 {print $4}')
((hi_ha > cal)) || { echo "No hi ha prou espai a $desti" >&2; exit 1; }

carpeta=$(mktemp -d -- "$desti/registres-$(date +%F)-XXXXXX")
tar -czf "$carpeta/registres.tar.gz" -- "${fitxers[@]}"
tar -dzf "$carpeta/registres.tar.gz"      # compara amb els originals; si no coincideix, el guió s'atura aquí
mkdir -p -- "$origen/arxivats"
mv -n -- "${fitxers[@]}" "$origen/arxivats/"
echo "Arxivats ${#fitxers[@]} fitxers a $carpeta. Els originals són a $origen/arxivats"
