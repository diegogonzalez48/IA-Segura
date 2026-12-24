#!/bin/bash
# Engega Open WebUI i Ollama amb el compose de la lliçó 6 i comprova que està tancat com diu la lliçó.
# Pensat per al CI: baixa uns quants GB i esborra els contenidors i volums de prova en acabar.
set -euo pipefail
cd "$(dirname "$0")/../exemples/l06-webui"
[[ ${CI:-} == true ]] || { echo "Aquesta prova només s'executa al CI" >&2; exit 2; }
WEBUI_SECRET_KEY=$(openssl rand -base64 32); export WEBUI_SECRET_KEY
trap 'docker compose logs --tail 40; docker compose down -v' EXIT
errors=0
mira() {  # mira DESCRIPCIÓ ESPERAT REBUT
  if [[ $2 == "$3" ]]; then echo "BÉ     $1"; else echo "ERROR  $1: esperava «$2» i he rebut «$3»"; errors=$((errors + 1)); fi
}
docker compose up -d --quiet-pull
for _ in {1..90}; do curl -fs http://127.0.0.1:3000/health >/dev/null && break; sleep 4; done

mira "La web respon a l'equip" 200 "$(curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1:3000/health)"
mira "El port 3000 només és a 127.0.0.1" 127.0.0.1:3000 "$(ss -Htln 'sport = :3000' | awk '{print $4}')"
mira "Ollama no té cap port a l'equip" "" "$(ss -Htln 'sport = :11434')"
mira "Open WebUI veu Ollama" 200 "$(docker compose exec -T webui python3 -c 'import urllib.request as u; print(u.urlopen("http://ollama:11434/api/version", timeout=10).status)')"
mira "Ollama no surt a Internet" tallat "$(docker compose exec -T ollama timeout 5 bash -c 'exec 3<>/dev/tcp/1.1.1.1/443' 2>/dev/null && echo surt || echo tallat)"

compte() {  # compte NOM: el registra i en torna el rol. Contrasenyes d'un sol ús, només per a aquesta prova.
  local clau; clau=$(openssl rand -hex 16)
  curl -s -H 'Content-Type: application/json' http://127.0.0.1:3000/api/v1/auths/signup \
    -d "{\"name\":\"$1\",\"email\":\"$1@empresa.lab\",\"password\":\"$clau\"}" |
    python3 -c 'import json,sys; d=json.load(sys.stdin); print(d.get("role") or d.get("detail"))'
}
mira "El primer compte és l'administrador" admin "$(compte primera)"
echo "       El segon compte rep: $(compte segona)"
curl -s http://127.0.0.1:3000/api/config | python3 -c '
import json, sys
d = json.load(sys.stdin); print("       Versió:", d.get("version")); print("       Funcions:", json.dumps(d.get("features", {})))'
((errors == 0)) || exit 1
echo "Tot correcte."
