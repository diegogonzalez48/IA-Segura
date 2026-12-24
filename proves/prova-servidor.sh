#!/bin/bash
# Prova la configuració de Nginx del laboratori 2 amb un Nginx de debò i un Ollama de mentida. No toca /etc.
set -euo pipefail
export PATH=/usr/sbin:/usr/bin:/sbin:/bin
arrel=$(cd "$(dirname "$0")/.." && pwd)
lab=$arrel/exemples/lab2-servidor
dir=$(mktemp -d)
python3 "$arrel/proves/fals_ollama.py" 11434 & fals=$!
trap 'kill "$fals" 2>/dev/null; [[ -f $dir/pid ]] && kill "$(<"$dir/pid")" 2>/dev/null; true' EXIT

mkdir "$dir/ia"
openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:prime256v1 -nodes -days 2 -subj "/CN=ia.empresa.lab" \
  -addext "subjectAltName=DNS:ia.empresa.lab,DNS:localhost" -keyout "$dir/ia/ia.key" -out "$dir/ia/ia.crt" 2>/dev/null
printf 'grup1:%s\n' "$(printf 'clau "de" prova' | openssl passwd -6 -stdin)" >"$dir/ia/usuaris"
chmod -R a+rX "$dir"
conf() {  # conf NOM: munta un nginx.conf sencer al voltant dels fitxers del laboratori
  { echo "pid $dir/pid; error_log $dir/error.log; events {} http { access_log $dir/access.log;"
    echo "client_body_temp_path $dir/a; proxy_temp_path $dir/b; fastcgi_temp_path $dir/c; uwsgi_temp_path $dir/d; scgi_temp_path $dir/e;"
    sed "s|/etc/nginx/ia/|$dir/ia/|" "$lab/ia-segura.conf" "$arrel/exemples/l06-webui/webui.conf"
    echo "}"; } >"$dir/$1"
}
conf bo.conf
nginx -q -t -c "$dir/bo.conf"
nginx -c "$dir/bo.conf"
sleep 1

"$lab/comprova.sh" servidor
# Aquí tot és el mateix equip: el port 11434 sí que respon, i aquesta és l'única comprovació que ha de fallar.
sortida=$(printf 'clau "de" prova\n' | "$lab/comprova.sh" client localhost:8443 "$dir/ia/ia.crt" grup1) || true
printf '%s\n' "$sortida"
[[ $(grep -c '^BÉ' <<<"$sortida") == 5 && $(grep -c '^ERROR  Ollama no és accessible directament' <<<"$sortida") == 1 ]]

prova() {  # prova ESPERAT opcions…
  local esperat=$1 rebut; shift
  rebut=$(curl --noproxy '*' -s -o /dev/null -w '%{http_code}' --cacert "$dir/ia/ia.crt" -u 'grup1:clau "de" prova' "$@")
  [[ $rebut == "$esperat" ]] || { echo "ERROR: esperava $esperat i he rebut $rebut: $*"; exit 1; }
}
prova 200 -d '{"model":"fals:1b","messages":[]}' https://localhost:8443/api/chat
prova 403 https://localhost:8443/api/chat
prova 403 https://localhost:8443/api/create
prova 403 https://localhost:8443/api/chat/../pull
head -c 1100000 /dev/zero | tr '\0' x >"$dir/gran"
prova 413 -d "@$dir/gran" https://localhost:8443/api/chat
limit=$(for _ in {1..20}; do curl --noproxy '*' -s -o /dev/null -w '%{http_code}\n' --cacert "$dir/ia/ia.crt" \
  -u 'grup1:clau "de" prova' https://localhost:8443/api/tags; done | sort | uniq -c)
grep -q 429 <<<"$limit" || { echo "ERROR: el límit de peticions no actua"; exit 1; }
echo "Límit de peticions: actua"

# Amb Ollama obert a la xarxa, la comprovació ha de fallar.
kill "$fals"; wait "$fals" 2>/dev/null || true
python3 "$arrel/proves/fals_ollama.py" 11434 0.0.0.0 & fals=$!
sleep 1
sortida=$("$lab/comprova.sh" servidor) || true
grep -q 'obert a la xarxa' <<<"$sortida" || { echo "ERROR: no detecta el port obert"; exit 1; }
echo "Port obert: es detecta"
echo "Tot correcte."
