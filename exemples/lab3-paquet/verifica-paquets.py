#!/usr/bin/env python3
"""Mira a PyPI si un paquet existeix i des de quan. No instal·la ni baixa res. Existir no vol dir ser de confiança."""
import datetime
import json
import re
import sys
import urllib.error
import urllib.request

if len(sys.argv) < 2:
    sys.exit(f"Ús: {sys.argv[0]} PAQUET…")
sospita = False
for nom in sys.argv[1:]:
    if not re.fullmatch(r"[A-Za-z0-9]([A-Za-z0-9._-]*[A-Za-z0-9])?", nom):
        sys.exit("Nom de paquet no vàlid")
    try:
        with urllib.request.urlopen(f"https://pypi.org/pypi/{nom}/json", timeout=15) as resposta:
            dades = json.load(resposta)
    except urllib.error.HTTPError as error:
        if error.code != 404:
            sys.exit(f"PyPI respon {error.code}")
        print(f"{nom}: NO EXISTEIX. Algú podria registrar aquest nom demà amb codi maliciós.")
        sospita = True
        continue
    except urllib.error.URLError as error:
        sys.exit(f"No puc connectar amb PyPI: {error.reason}")
    dates = sorted(f["upload_time_iso_8601"][:10] for v in dades["releases"].values() for f in v)
    if not dates:
        print(f"{nom}: existeix, però no té cap fitxer publicat.")
        sospita = True
        continue
    dies = (datetime.date.today() - datetime.date.fromisoformat(dates[0])).days
    nou = dies < 90
    sospita |= nou
    print(f"{nom}: existeix des del {dates[0]} ({len(dades['releases'])} versions, l'última del {dates[-1]})"
          + (". MOLT NOU: desconfia'n." if nou else "."))
sys.exit(1 if sospita else 0)
