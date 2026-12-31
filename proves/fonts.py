#!/usr/bin/env python3
"""Falla si una pàgina enllaça un domini que no és a proves/fonts.txt. Abans d'afegir-n'hi cap, mireu qui n'és el responsable."""
import pathlib
import re
import sys
from urllib.parse import urlsplit

ARREL = pathlib.Path(__file__).resolve().parent.parent


def llista(text: str) -> set[str]:
    return {x for x in (linia.split("#")[0].strip() for linia in text.splitlines()) if x}


def acceptat(url: str, dominis: set[str]) -> bool:
    nom = (urlsplit(url).hostname or "").split(".")
    return any(".".join(nom[i:]) in dominis for i in range(len(nom)))


def main() -> int:
    dominis = llista((ARREL / "proves/fonts.txt").read_text(encoding="utf-8"))
    dolents = []
    for f in [ARREL / "README.md", *sorted((ARREL / "docs").rglob("*.md"))]:
        for n, linia in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            dolents += [f"{f.relative_to(ARREL)}:{n}: {u}" for u in re.findall(r'(?:\]\(<?|href=")(https?://[^)\s">]+)', linia)
                        if not acceptat(u, dominis)]
    print("\n".join(dolents) or f"Tots els enllaços són a la llista de {len(dominis)} dominis.")
    return bool(dolents)


if __name__ == "__main__":
    sys.exit(main())
