#!/usr/bin/env python3
"""Vigila els dominis externs de les pàgines que recomanen webs.

Falla si un domini s'ha registrat de nou després de la revisió (senyal que va caducar i algú altre l'ha comprat)
o si un enllaç acaba en un domini diferent. No detecta un web atacat que conserva el domini.
"""
import datetime
import json
import pathlib
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

REVISIO = datetime.date(2026, 12, 25)  # canvieu-la només després de revisar els dominis a mà
PAGINES = ("l11-agents.md", "usos.md", "hugging-face.md", "classificacions.md", "fabricants.md", "multimedia.md", "imatge-3d.md", "maquinari.md", "realitat.md",
           "altres-usos.md", "avisos.md", "fallades.md", "models.md", "nuvol.md")
# Redireccions revisades a mà: domini de l'enllaç -> dominis on pot acabar.
PERMESES = {
    "microsoft.com": {"copilot.com"},  # Microsoft, 25/12/2026
    "google.dev": {"deepmind.google", "google.com"},  # tots de Google, 31/12/2026
}
AGENT = {"User-Agent": "Mozilla/5.0 (IA-Segura; revisio de dominis)"}


def domini(url: str) -> str:
    return ".".join((urllib.parse.urlsplit(url).hostname or "").lower().split(".")[-2:])


def enllacos(text: str) -> set[str]:
    return set(re.findall(r"\]\((https://[^)\s]+)\)", text))


def data_registre(resposta: dict) -> datetime.date | None:
    for fet in resposta.get("events", []):
        if fet.get("eventAction") == "registration":
            return datetime.date.fromisoformat(fet["eventDate"][:10])
    return None


def mala_redireccio(origen: str, final: str) -> bool:
    a, b = domini(origen), domini(final)
    return a != b and b not in PERMESES.get(a, set())


def obre(url: str):
    return urllib.request.urlopen(urllib.request.Request(url, headers=AGENT), timeout=25)


def servidors() -> dict[str, str]:
    """Llista oficial de la IANA: quin servidor respon per cada terminació."""
    with obre("https://data.iana.org/rdap/dns.json") as r:
        return {t: urls[0] for tlds, urls in json.load(r)["services"] for t in tlds}


def motiu(e: Exception) -> str:
    return str(getattr(e, "reason", "") or e or type(e).__name__)[:120]


def prova() -> None:
    assert domini("https://club.aina.bsc.es/x") == "bsc.es"
    assert mala_redireccio("https://exemple.org/", "https://casino.test/")
    assert not mala_redireccio("https://exemple.org/", "https://www.exemple.org/a")
    nou = {"events": [{"eventAction": "registration", "eventDate": "2027-03-01T00:00:00Z"}]}
    assert data_registre(nou) > REVISIO
    assert data_registre({}) is None


def main() -> int:
    prova()
    docs = pathlib.Path(__file__).resolve().parent.parent / "docs"
    urls = set().union(*(enllacos((docs / p).read_text(encoding="utf-8")) for p in PAGINES))
    problemes, dubtes = [], []
    for url in sorted(urls):
        try:
            with obre(url) as r:
                final = r.geturl()
        except urllib.error.HTTPError as e:
            final = e.geturl() or url
        except Exception as e:  # noqa: BLE001 - un web caigut no és un canvi de propietari
            dubtes.append(f"{url}: no respon ({motiu(e)})")
            continue
        if mala_redireccio(url, final):
            problemes.append(f"{url} acaba a **{domini(final)}**")
    dominis = sorted({domini(u) for u in urls})
    comprovats = 0
    rdap = servidors()
    for d in dominis:
        servidor = rdap.get(d.rsplit(".", 1)[-1])
        if not servidor:
            dubtes.append(f"{d}: aquest registre no té consulta pública")
            continue
        time.sleep(2)  # els registres limiten les consultes seguides
        try:
            with obre(f"{servidor.rstrip('/')}/domain/{d}") as r:
                data = data_registre(json.load(r))
        except Exception as e:  # noqa: BLE001
            dubtes.append(f"{d}: registre no consultable ({motiu(e)})")
            continue
        if data is None:
            dubtes.append(f"{d}: el registre no diu la data")
            continue
        comprovats += 1
        if data > REVISIO:
            problemes.append(f"{d}: **registrat de nou el {data}**")
    print(f"# Dominis\n\n{len(urls)} enllaços i {comprovats} de {len(dominis)} dominis amb data de registre.\n")
    for titol, llista in (("Problemes", problemes), ("Sense comprovar", dubtes)):
        print(f"## {titol}: {len(llista)}\n")
        for x in llista:
            print(f"- {x}")
        print()
    return 1 if problemes or comprovats == 0 else 0


if __name__ == "__main__":
    sys.exit(main())
