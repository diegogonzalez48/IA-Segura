#!/bin/bash
# comprova.sh — comprova el servidor d'IA del laboratori 2. No canvia res.
#   comprova.sh servidor                          al mateix servidor
#   comprova.sh client NOM:PORT CERTIFICAT USUARI des d'una altra màquina (demana la contrasenya)
# Codis de sortida: 0 tot bé, 1 hi ha errors, 2 ús incorrecte.
set -uo pipefail
export PATH=/usr/sbin:/usr/bin LC_ALL=C.UTF-8
readonly MINIMA=0.35.0
errors=0
be()   { printf 'BÉ     %s\n' "$1"; }
mal()  { printf 'ERROR  %s\n' "$1"; errors=$((errors + 1)); }
avis() { printf 'AVÍS   %s\n' "$1"; }

servidor() {
  local versio escolta entorn
  versio=$(curl --noproxy '*' -s --max-time 5 http://127.0.0.1:11434/api/version | sed -n 's/.*"version": *"\([0-9.]*\).*/\1/p')
  if [[ -z $versio ]]; then
    mal "Ollama no respon a 127.0.0.1:11434"
  elif [[ $(printf '%s\n' "$MINIMA" "$versio" | sort -V | head -n1) == "$MINIMA" ]]; then
    be "Ollama $versio (mínim $MINIMA)"
  else
    mal "Ollama $versio és massa antic: cal $MINIMA o posterior"
  fi

  escolta=$(ss -Htln 'sport = :11434' | awk '{print $4}')
  if [[ -z $escolta ]]; then
    mal "Ningú no escolta al port 11434"
  elif grep -qvE '^(127\.0\.0\.1|\[::1\]):11434$' <<<"$escolta"; then
    mal "El port 11434 és obert a la xarxa: ${escolta//$'\n'/, }"
  else
    be "El port 11434 només escolta a l'equip"
  fi

  entorn=$(systemctl show ollama -p Environment --value 2>/dev/null)
  if [[ -z $entorn ]]; then
    avis "No puc llegir la configuració del servei (hi ha systemd?)"
  elif [[ " $entorn " == *" OLLAMA_NO_CLOUD=1 "* ]]; then
    be "Funcions de núvol desactivades"
  else
    mal "Falta OLLAMA_NO_CLOUD=1 al servei"
  fi
}

# codi ESPERAT DESCRIPCIÓ [opcions de curl]: compara el codi HTTP. 000 vol dir que no hi ha connexió.
codi() {
  local esperat=$1 text=$2 rebut
  shift 2
  rebut=$(curl --noproxy '*' -s -o /dev/null -w '%{http_code}' --max-time 10 "$@")
  if [[ $rebut == "$esperat" ]]; then be "$text ($rebut)"; else mal "$text: esperava $esperat i he rebut $rebut"; fi
}

client() {
  local desti=$1 cert=$2 usuari=$3 clau
  local base=https://$desti
  if [[ -t 0 ]]; then read -rsp "Contrasenya de $usuari: " clau; echo; else read -r clau; fi
  clau=${clau//\\/\\\\}; clau=${clau//\"/\\\"}
  codi 000 "Ollama no és accessible directament" "http://${desti%:*}:11434/api/tags"
  codi 401 "Sense contrasenya no s'entra" --cacert "$cert" "$base/api/tags"
  codi 000 "Sense el certificat bo, el client no es connecta" "$base/api/tags"
  # La contrasenya va per l'entrada estàndard: no surt a «ps».
  codi 200 "Amb contrasenya es veuen els models" --cacert "$cert" --config - "$base/api/tags" <<<"user = \"$usuari:$clau\""
  codi 403 "No es poden baixar models" --cacert "$cert" --config - -d '{}' "$base/api/pull" <<<"user = \"$usuari:$clau\""
  codi 403 "No es poden esborrar models" --cacert "$cert" --config - -X DELETE -d '{}' "$base/api/delete" <<<"user = \"$usuari:$clau\""
}

case ${1:-} in
  servidor) (($# == 1)) || { sed -n '2,5p' "$0" >&2; exit 2; }; servidor ;;
  client) (($# == 4)) || { sed -n '2,5p' "$0" >&2; exit 2; }; client "$2" "$3" "$4" ;;
  *) sed -n '2,5p' "$0" >&2; exit 2 ;;
esac
((errors == 0)) || { printf '\n%d errors.\n' "$errors"; exit 1; }
printf '\nTot correcte.\n'
