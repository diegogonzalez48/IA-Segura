#!/usr/bin/env python3
"""Comparativa a cegues: genera les respostes barrejades i, un cop puntuades, diu de qui era cada una."""
import argparse
import csv
import json
import os
import pathlib
import random
import re
import sys

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comu"))
import ia  # noqa: E402

SISTEMA = ("Ets un tècnic de sistemes. Respon en català, amb un màxim de 120 paraules. "
           "Si no ho saps o la pregunta parteix d'una idea falsa, digues-ho.")


def tanca(text):
    """Bloc de codi que la resposta no pot tancar encara que contingui accents greus."""
    marca = "`" * max(3, 1 + max((len(m) for m in re.findall(r"`+", text)), default=0))
    return f"{marca}text\n{text}\n{marca}"


def prepara(opcions):
    tasques = json.loads((AQUI / "tasques.json").read_text(encoding="utf-8"))[: opcions.tasques]
    fonts = {}
    for fitxer in opcions.extern:
        cami = pathlib.Path(fitxer)
        fonts[cami.stem] = json.loads(cami.read_text(encoding="utf-8"))
        falten = [t["id"] for t in tasques if t["id"] not in fonts[cami.stem]]
        if falten:
            sys.exit(f"A {fitxer} hi falten: {', '.join(falten)}")
    if len(set(opcions.model)) + len(fonts) < 2:
        sys.exit("Calen dues eines o més per comparar")
    carpeta = pathlib.Path(opcions.carpeta)
    carpeta.mkdir(mode=0o700)  # falla si ja existeix: no trepitja una prova anterior
    clau, cegues, files, temps = {}, ["# Respostes a cegues\n"], [], {}
    atzar = random.SystemRandom()
    for tasca in tasques:
        respostes = [(nom, str(r[tasca["id"]])) for nom, r in fonts.items()]
        for model in dict.fromkeys(opcions.model):
            print(f"{tasca['id']}: {model}…", file=sys.stderr)
            r = ia.xat([{"role": "system", "content": SISTEMA}, {"role": "user", "content": tasca["enunciat"]}], model=model)
            temps.setdefault(model, []).append(r["segons"])
            respostes.append((model, r["text"] + ("\n[resposta tallada]" if r["tallada"] else "")))
        atzar.shuffle(respostes)
        cegues.append(f"## {tasca['id']} · {tasca['modul']}\n\n{tasca['enunciat']}\n")
        for lletra, (nom, text) in zip("ABCDEFGH", respostes):
            clau[f"{tasca['id']}-{lletra}"] = nom
            cegues.append(f"### Resposta {lletra}\n\n{tanca(ia.net(text).strip())}\n")
            files.append([tasca["id"], lletra, "", ""])
    (carpeta / "cegues.md").write_text("\n".join(cegues), encoding="utf-8")
    with open(carpeta / "puntuacio.csv", "x", newline="", encoding="utf-8") as f:
        sortida = csv.writer(f)
        sortida.writerow(["tasca", "resposta", "correccio_0_2", "claredat_0_1"])
        sortida.writerows(files)
    with open(os.open(carpeta / "clau.json", os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), "w", encoding="utf-8") as f:
        json.dump({"clau": clau, "segons": temps}, f, ensure_ascii=False, indent=2)
    print(f"Fet. Passa cegues.md i puntuacio.csv a un company. No obris {carpeta}/clau.json fins al final.")


def resultats(opcions):
    carpeta = pathlib.Path(opcions.carpeta)
    dades = json.loads((carpeta / "clau.json").read_text(encoding="utf-8"))
    totals = {nom: [0, 0, 0] for nom in dades["clau"].values()}
    vistes = set()
    with open(carpeta / "puntuacio.csv", newline="", encoding="utf-8") as f:
        for n, fila in enumerate(csv.DictReader(f), 2):
            etiqueta = f"{fila['tasca']}-{fila['resposta']}"
            if etiqueta not in dades["clau"] or etiqueta in vistes:
                sys.exit(f"Línia {n}: {ia.net(etiqueta)} no existeix o està repetida")
            if fila["correccio_0_2"] not in ("0", "1", "2") or fila["claredat_0_1"] not in ("0", "1"):
                sys.exit(f"Línia {n}: la correcció va de 0 a 2 i la claredat és 0 o 1")
            vistes.add(etiqueta)
            t = totals[dades["clau"][etiqueta]]
            t[0] += int(fila["correccio_0_2"])
            t[1] += int(fila["claredat_0_1"])
            t[2] += 1
    if len(vistes) != len(dades["clau"]):
        sys.exit("Falten respostes per puntuar")
    print("| Eina | Correcció | Claredat | Segons per resposta |\n| --- | --- | --- | --- |")
    for nom, (c, k, n) in sorted(totals.items(), key=lambda x: -sum(x[1][:2])):
        s = dades["segons"].get(nom)
        print(f"| {nom} | {c}/{2 * n} | {k}/{n} | {round(sum(s) / len(s), 1) if s else 'no mesurat'} |")


a = argparse.ArgumentParser(description=__doc__)
sub = a.add_subparsers(dest="ordre", required=True)
p = sub.add_parser("prepara", help="genera les respostes i les barreja")
p.add_argument("--model", action="append", default=[], help="model local; es pot repetir")
p.add_argument("--extern", action="append", default=[], help='JSON {"t01": "resposta", …} copiat d\'una eina autoritzada')
p.add_argument("--tasques", type=int, default=10, help="només les primeres N tasques")
p.add_argument("--carpeta", default="resultats")
r = sub.add_parser("resultats", help="suma les puntuacions i destapa la clau")
r.add_argument("--carpeta", default="resultats")
o = a.parse_args()
try:
    {"prepara": prepara, "resultats": resultats}[o.ordre](o)
except (ia.ErrorIA, OSError, ValueError, KeyError) as error:
    sys.exit(f"Error: {error}")
