#!/usr/bin/env python3
"""Canvia adreces, correus, MAC, usuaris d'SSH i noms indicats per etiquetes. Llegeix l'entrada estàndard.

  pseudonimitza.py --nom srv01 --taula taula.json < registre.log > registre-net.log

La mateixa dada rep sempre la mateixa etiqueta. La taula permet desfer el canvi: guarda-la com una contrasenya.
Això és pseudonimitzar, no anonimitzar. No ho detecta tot: revisa el resultat a mà.
"""
import argparse
import ipaddress
import json
import os
import re
import sys

a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
a.add_argument("--nom", action="append", default=[], help="nom de persona, equip o domini; es pot repetir")
a.add_argument("--taula", help="fitxer nou on desar les equivalències (permisos 600)")
o = a.parse_args()
taula = {}


def etiqueta(tipus, valor):
    clau = (tipus, valor.lower())
    if clau not in taula:
        taula[clau] = f"{tipus}-{sum(t == tipus for t, _ in taula) + 1}"
    return taula[clau]


def adreca(m):
    try:
        return etiqueta("IP", str(ipaddress.ip_address(m[0])))
    except ValueError:
        return m[0]  # hores i altres nombres que no són cap adreça


def neteja(linia):
    # L'usuari el tria qui es connecta i pot tenir espais: es treu sencer, fins a l'últim « from ».
    linia = re.sub(r"((?:Failed|Accepted) \S+ for (?:invalid user )?)(.+)( from \S+ port \d+)",
                   lambda m: m[1] + etiqueta("USUARI", m[2]) + m[3], linia)
    linia = re.sub(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+", lambda m: etiqueta("CORREU", m[0]), linia)
    linia = re.sub(r"\b(?:[0-9A-Fa-f]{2}[:-]){5}[0-9A-Fa-f]{2}\b", lambda m: etiqueta("MAC", m[0]), linia)
    linia = re.sub(r"(?<![\w.])\d{1,3}(?:\.\d{1,3}){3}(?![\w])", adreca, linia)  # també «IP:port»
    linia = re.sub(r"(?<![\w.:])[0-9A-Fa-f]*:[0-9A-Fa-f:]*:[0-9A-Fa-f:.]*(?![\w:])", adreca, linia)
    for nom in sorted(o.nom, key=len, reverse=True):
        linia = re.sub(rf"(?<!\w){re.escape(nom)}(?!\w)", lambda m: etiqueta("NOM", m[0]), linia, flags=re.I)
    return linia


try:
    for linia in sys.stdin:
        sys.stdout.write(neteja(linia))
    if o.taula:
        with open(os.open(o.taula, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), "w", encoding="utf-8") as f:
            json.dump({e: v for (_, v), e in taula.items()}, f, ensure_ascii=False, indent=2)
except (OSError, UnicodeDecodeError) as error:
    sys.exit(f"Error: {error}")
print(f"{len(taula)} dades canviades. Revisa el resultat a mà.", file=sys.stderr)
