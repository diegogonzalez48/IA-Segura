#!/usr/bin/env python3
"""Compara una transcripció amb el text correcte. Només biblioteca estàndard, sense xarxa.

    python3 mesura.py text.txt transcripcio.txt [--claus claus.txt]

Dona la taxa d'error per paraula (WER): canviades + perdudes + afegides, dividit per les paraules correctes.
Surt amb 1 si s'ha perdut alguna idea clau.
"""
import argparse
import pathlib
import re
import sys
import unicodedata


def paraules(text):
    """Minúscules i sense puntuació. L'apòstrof separa: «l'equip» són dues paraules."""
    text = unicodedata.normalize("NFC", text).lower().replace("’", "'")
    return re.findall(r"\w+(?:[·.\-]\w+)*", text)


def compara(bo, prova):
    """Alineació amb el mínim de canvis. Torna una llista de (tipus, correcta, transcrita)."""
    n, m = len(bo), len(prova)
    cost = [[i + j if not i or not j else 0 for j in range(m + 1)] for i in range(n + 1)]
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            cost[i][j] = min(cost[i - 1][j - 1] + (bo[i - 1] != prova[j - 1]), cost[i - 1][j] + 1, cost[i][j - 1] + 1)
    canvis, i, j = [], n, m
    while i or j:
        if i and j and cost[i][j] == cost[i - 1][j - 1] + (bo[i - 1] != prova[j - 1]):
            if bo[i - 1] != prova[j - 1]:
                canvis.append(("canviada", bo[i - 1], prova[j - 1]))
            i, j = i - 1, j - 1
        elif i and cost[i][j] == cost[i - 1][j] + 1:
            canvis.append(("perduda", bo[i - 1], "—"))
            i -= 1
        else:
            canvis.append(("afegida", "—", prova[j - 1]))
            j -= 1
    return canvis[::-1]


def hi_es(idea, prova):
    """Cert si alguna de les formes de la idea surt sencera a la transcripció."""
    text = f" {' '.join(prova)} "
    return any(f" {' '.join(paraules(forma))} " in text for forma in idea.split("|"))


def main():
    a = argparse.ArgumentParser(description="Mesura una transcripció.")
    a.add_argument("correcte", type=pathlib.Path)
    a.add_argument("transcrit", type=pathlib.Path)
    a.add_argument("--claus", type=pathlib.Path)
    a = a.parse_args()
    bo, prova = (paraules(f.read_text(encoding="utf-8")) for f in (a.correcte, a.transcrit))
    if not bo:
        sys.exit("El text correcte és buit")
    canvis = compara(bo, prova)
    print(f"WER: {100 * len(canvis) / len(bo):.1f} % ({len(canvis)} errors en {len(bo)} paraules)")
    for tipus, x, y in canvis:
        print(f"  {tipus:9} {x} -> {y}")
    perdudes = 0
    if a.claus:
        linies = [x.strip() for x in a.claus.read_text(encoding="utf-8").splitlines()]
        print("Idees clau:")
        for idea in (x for x in linies if x and not x.startswith("#")):
            be = hi_es(idea, prova)
            perdudes += not be
            print(f"  {'bé' if be else 'PERDUDA':8} {idea.split('|')[0].strip()}")
    return 1 if perdudes else 0


if __name__ == "__main__":
    sys.exit(main())
