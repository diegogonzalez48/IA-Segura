#!/usr/bin/env python3
"""Llista en Markdown les pàgines i la seva data de revisió. Amb --estricte, falla si alguna data falta o és incorrecta."""
import datetime
import pathlib
import re
import sys

SENSE_DATA = {"index.md", "responsabilitat.md", "canvis.md", "vigencia.md"}
PATRO = re.compile(r'class="revisio" data-revisio="(\d{4}-\d\d-\d\d)" data-dies="(\d+)">Última revisió: <strong>(\d\d/\d\d/\d{4})<')

avui = datetime.datetime.now(datetime.timezone.utc).date()
docs = pathlib.Path(__file__).resolve().parent.parent / "docs"
errors = 0
for fitxer in sorted(docs.rglob("*.md")):
    if fitxer.name in SENSE_DATA:
        continue
    trobat = PATRO.search(fitxer.read_text(encoding="utf-8"))
    if not trobat:
        print(f"- [ ] `{fitxer.relative_to(docs)}`: **falta la data de revisió**")
        errors += 1
        continue
    data = datetime.date.fromisoformat(trobat[1])
    if data.strftime("%d/%m/%Y") != trobat[3] or data > avui:
        print(f"- [ ] `{fitxer.relative_to(docs)}`: **les dues dates no coincideixen o són futures**")
        errors += 1
        continue
    dies = (avui - data).days
    estat = "**CADUCADA**" if dies > int(trobat[2]) else "dins del termini"
    print(f"- [ ] `{fitxer.relative_to(docs)}`: fa {dies} dies (màxim {trobat[2]}), {estat}")
sys.exit(1 if errors and "--estricte" in sys.argv else 0)
