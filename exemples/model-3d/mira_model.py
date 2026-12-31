#!/usr/bin/env python3
"""Mira un fitxer 3D abans d'obrir-lo al laminador. Només biblioteca estàndard: no extreu ni executa res.

    python3 mira_model.py peca.stl
    python3 mira_model.py projecte.3mf

STL: mides i arestes obertes. 3MF: rutes que surten de la carpeta i ordres de postprocessament.
Surt amb 1 si hi ha algun avís. «Cap avís» no vol dir que el fitxer sigui segur.
"""
import collections
import pathlib
import re
import struct
import sys
import zipfile

MAXIM = 200_000_000  # bytes: no llegim fitxers més grans, ni descomprimits


def triangles(dades):
    """Torna una llista de triangles: cada un, tres punts (x, y, z)."""
    if len(dades) >= 84:
        n = struct.unpack_from("<I", dades, 80)[0]
        if len(dades) == 84 + 50 * n:  # STL binari
            return [tuple(struct.unpack_from("<3f", dades, 84 + 50 * i + 12 * v) for v in (1, 2, 3)) for i in range(n)]
    punts = [tuple(map(float, p)) for p in
             re.findall(r"vertex\s+(\S+)\s+(\S+)\s+(\S+)", dades.decode("ascii", "replace"))]
    if not punts or len(punts) % 3:
        raise ValueError("no sembla un STL")
    return [tuple(punts[i:i + 3]) for i in range(0, len(punts), 3)]


def mira_stl(dades):
    cares = triangles(dades)
    if not cares:
        raise ValueError("l'STL és buit")
    eixos = list(zip(*(p for c in cares for p in c)))
    mides = [max(e) - min(e) for e in eixos]
    print(f"{len(cares)} triangles · {' x '.join(f'{m:.1f}' for m in mides)} (l'STL no diu la unitat: el laminador hi posa mm)")
    arestes = collections.Counter(frozenset((c[i], c[i - 1])) for c in cares for i in range(3))
    obertes = sum(1 for n in arestes.values() if n != 2)
    return [f"{obertes} arestes obertes o repetides: la malla no és tancada"] if obertes else []


def mira_3mf(ruta):
    avisos = []
    with zipfile.ZipFile(ruta) as z:
        fitxes = z.infolist()
        print(f"{len(fitxes)} fitxers a dins")
        if sum(f.file_size for f in fitxes) > MAXIM:
            return ["descomprimit és massa gran: no l'obriu"]
        for f in fitxes:
            nom = f.filename.replace("\\", "/")
            if nom.startswith("/") or ":" in nom or ".." in nom.split("/"):
                avisos.append(f"ruta que surt de la carpeta: {f.filename!r}")
            if nom.lower().endswith((".config", ".ini", ".json", ".gcode", ".xml")):
                text = z.read(f).decode("utf-8", "replace")
                for m in re.finditer(r'"?post_process"?[ \t]*[=:][ \t]*(\[[^\]]*\]|[^\r\n]*)', text):
                    if m[1].strip(' \t"[],;'):
                        avisos.append(f"ordre de postprocessament a {f.filename!r}: {m[1].strip()[:120]!r}")
    return avisos


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    ruta = pathlib.Path(sys.argv[1])
    try:
        if ruta.stat().st_size > MAXIM:
            sys.exit("Fitxer massa gran")
        avisos = mira_3mf(ruta) if zipfile.is_zipfile(ruta) else mira_stl(ruta.read_bytes())
    except (OSError, ValueError, RuntimeError, zipfile.BadZipFile) as error:
        sys.exit(f"No el puc llegir: {error}")
    for a in avisos:
        print(f"AVÍS  {a}")
    print("Cap avís. No vol dir que sigui segur." if not avisos else "No l'obriu fins a aclarir-ho.")
    return 1 if avisos else 0


if __name__ == "__main__":
    sys.exit(main())
