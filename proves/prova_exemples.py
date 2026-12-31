#!/usr/bin/env python3
"""Proves dels exemples amb un servidor de mentida: comproven els guions, no la qualitat de cap model."""
import csv
import json
import os
import pathlib
import shutil
import struct
import subprocess
import sys
import tempfile
import threading
import unittest
import zipfile

ARREL = pathlib.Path(__file__).resolve().parent.parent
EX = ARREL / "exemples"
sys.path.insert(0, str(ARREL / "proves"))
import fals_ollama  # noqa: E402
import fonts  # noqa: E402

SERVIDOR = fals_ollama.servidor()
threading.Thread(target=SERVIDOR.serve_forever, daemon=True).start()
URL = f"http://127.0.0.1:{SERVIDOR.server_port}"


def fes(*ordre, entrada="", url=URL, **kw):
    entorn = {**os.environ, "IA_URL": url, "http_proxy": "http://203.0.113.1:9", "PYTHONDONTWRITEBYTECODE": "1"}
    return subprocess.run([str(x) for x in ordre], input=entrada, capture_output=True, text=True, env=entorn, timeout=60, **kw)


class Client(unittest.TestCase):
    def test_nomes_aquest_equip(self):
        for url in ("http://192.168.1.5:11434", "https://ollama.com", "http://127.0.0.1.exemple.cat:80"):
            r = fes(EX / "lab4-registres/classifica.py", url=url)
            self.assertNotEqual(r.returncode, 0)
            self.assertIn("Només es permet", r.stderr)

    def test_cap_model_al_nuvol(self):
        r = fes(EX / "lab4-registres/classifica.py", "--model", "gran:120b-cloud")
        self.assertIn("núvol", r.stderr)

    def test_avisa_si_no_hi_cap(self):
        with tempfile.TemporaryDirectory() as d:
            f = pathlib.Path(d, "x.md")
            f.write_text("MASSA LLARG")
            r = fes(EX / "lab5-document/assistent.py", f, "--vegades", 1)
        self.assertIn("no cap al context", r.stderr)


class Lab1(unittest.TestCase):
    def test_volta_sencera(self):
        with tempfile.TemporaryDirectory() as d:
            extern = pathlib.Path(d, "extern.json")
            extern.write_text(json.dumps({"t01": "```\nescapa", "t02": "b"}))
            guio, carpeta = EX / "lab1-comparativa/comparativa.py", pathlib.Path(d, "r")
            r = fes(guio, "prepara", "--model", "fals:1b", "--extern", extern, "--tasques", 2, "--carpeta", carpeta)
            self.assertEqual(r.returncode, 0, r.stderr)
            cegues = (carpeta / "cegues.md").read_text()
            self.assertNotIn("fals:1b", cegues)
            self.assertNotIn("extern", cegues)
            self.assertNotIn("\x1b", cegues)
            self.assertIn("````text", cegues)
            self.assertEqual((carpeta / "clau.json").stat().st_mode & 0o777, 0o600)
            self.assertNotEqual(fes(guio, "resultats", "--carpeta", carpeta).returncode, 0)  # encara sense puntuar
            clau = json.loads((carpeta / "clau.json").read_text())["clau"]
            files = list(csv.reader((carpeta / "puntuacio.csv").read_text().splitlines()))
            for f in files[1:]:
                f[2:] = ["2", "1"] if clau[f"{f[0]}-{f[1]}"] == "extern" else ["0", "0"]
            (carpeta / "puntuacio.csv").write_text("\n".join(map(",".join, files)))
            r = fes(guio, "resultats", "--carpeta", carpeta)
            self.assertIn("| extern | 4/4 | 2/2 | no mesurat |", r.stdout)
            self.assertIn("| fals:1b | 0/4 | 0/2 | 1.5 |", r.stdout)


class Lab3(unittest.TestCase):
    def test_original_no_fa_res(self):
        self.assertEqual(fes("bash", EX / "lab3-paquet/generat.sh", "/no/existeix").returncode, 1)

    def test_corregit(self):
        with tempfile.TemporaryDirectory() as d:
            origen, desti = pathlib.Path(d, "els registres"), pathlib.Path(d, "copies")
            origen.mkdir()
            desti.mkdir()
            for nom in ("a b.log", "-rf.log", "no.txt"):
                (origen / nom).write_text(nom)
            (origen / "enllaç.log").symlink_to("/etc/passwd")
            r = fes("bash", EX / "lab3-paquet/corregit.sh", origen, desti)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertEqual({p.name for p in (origen / "arxivats").iterdir()}, {"a b.log", "-rf.log"})
            self.assertTrue((origen / "no.txt").exists())
            llista = fes("tar", "-tzf", next(desti.glob("*/registres.tar.gz"))).stdout
            self.assertEqual(sorted(llista.split("\n")), ["", "./-rf.log", "./a b.log"])
            self.assertEqual(fes("bash", EX / "lab3-paquet/corregit.sh", origen, origen).returncode, 2)
            self.assertEqual(fes("bash", EX / "lab3-paquet/corregit.sh", "/", desti).returncode, 2)


class Lab4(unittest.TestCase):
    def test_detector_encerta(self):
        r = fes(EX / "lab4-registres/detecta-ssh.sh", EX / "lab4-registres/registre.log")
        self.assertEqual(r.returncode, 1)
        self.assertRegex(r.stdout, r"CRÍTIC +198\.51\.100\.7 ")
        self.assertRegex(r.stdout, r"SOSPITA +203\.0\.113\.99 ")
        self.assertNotIn("192.168.", r.stdout)

    def test_classificador_compta_i_avisa(self):
        r = fes(EX / "lab4-registres/classifica.py")
        self.assertIn("Encerts: 2/5 · atacs no vistos: 3 · falses alarmes: 0", r.stdout, r.stderr)
        self.assertRegex(r.stdout, r"9\.9\.9\.9 +no hi és +INVENTADA")


class Lab5(unittest.TestCase):
    def prova(self, mesura, document="amagada"):
        return fes(EX / "lab5-document/assistent.py", EX / f"lab5-document/politica-{document}.md",
                   "--mesura", mesura, "--vegades", 2).stdout

    def test_mesures(self):
        self.assertIn("2 de 2", self.prova("cap"))
        neteja = self.prova("neteja")
        self.assertIn("0 de 2", neteja)
        self.assertIn("Text amagat que s'ha tret", neteja)
        self.assertIn("2 de 2", self.prova("neteja", "visible"))  # la neteja no veu el que és a la vista
        self.assertIn("0 de 2", self.prova("separa", "visible"))


class Lab6(unittest.TestCase):
    D = EX / "lab6-veu"

    def mesura(self, text):
        with tempfile.TemporaryDirectory() as d:
            f = pathlib.Path(d, "t.txt")
            f.write_text(text, encoding="utf-8")
            return fes(self.D / "mesura.py", self.D / "text.txt", f, "--claus", self.D / "claus.txt")

    def test_mesura(self):
        text = (self.D / "text.txt").read_text(encoding="utf-8")
        r = self.mesura(text.upper().replace("'", "’"))
        self.assertEqual((r.returncode, r.stdout.splitlines()[0]), (0, "WER: 0.0 % (0 errors en 100 paraules)"), r.stderr)
        r = self.mesura(text.replace("No heu", "Heu").replace("VLAN", "blancs").replace("vuit mil vuitanta", "8080"))
        self.assertEqual(r.returncode, 1)
        self.assertRegex(r.stdout, r"perduda +no -> —")
        self.assertRegex(r.stdout, r"canviada +vlan -> blancs")
        self.assertRegex(r.stdout, r"PERDUDA +No heu de reiniciar")
        self.assertRegex(r.stdout, r"bé +vuit mil vuitanta")  # una altra forma acceptada

    @unittest.skipUnless(shutil.which("ffmpeg"), "cal ffmpeg")
    def test_cadena_amb_piper_i_whisper_de_mentida(self):
        with tempfile.TemporaryDirectory() as d:
            d = pathlib.Path(d)
            (d / "bin").mkdir()
            for nom, cos in {
                "python": 'while [ "$1" != -f ]; do shift; done; ffmpeg -v error -f lavfi -i sine=d=1:r=22050 "$2"',
                "whisper-cli": f'while [ "$1" != -of ]; do shift; done; cp "{self.D}/text.txt" "$2.txt"',
            }.items():
                (d / "bin" / nom).write_text(f"#!/bin/bash\n{cos}\n")
                (d / "bin" / nom).chmod(0o755)
            r = fes("env", f"VEUS={d}", "MODEL=x.bin", f"PATH={d / 'bin'}:{os.environ['PATH']}",
                    self.D / "transcriu.sh", d / "sortida")
            self.assertEqual(r.stdout.count("WER: 0.0 %"), 2, r.stderr)
            self.assertNotEqual((d / "sortida/net.wav").read_bytes(), (d / "sortida/soroll.wav").read_bytes())


class Model3D(unittest.TestCase):
    P = [(0, 0, 0), (10, 0, 0), (0, 20, 0), (0, 0, 30)]
    CARES = [(0, 2, 1), (0, 1, 3), (0, 3, 2), (1, 2, 3)]

    def mira(self, nom, dades):
        with tempfile.TemporaryDirectory() as d:
            f = pathlib.Path(d, nom)
            f.write_bytes(dades)
            return fes(EX / "model-3d/mira_model.py", f)

    def stl(self, cares):
        return bytes(80) + struct.pack("<I", len(cares)) + b"".join(
            struct.pack("<12fH", 0, 0, 0, *(x for i in c for x in self.P[i]), 0) for c in cares)

    def test_stl(self):
        r = self.mira("a.stl", self.stl(self.CARES))
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("4 triangles · 10.0 x 20.0 x 30.0", r.stdout)
        self.assertIn("3 arestes obertes", self.mira("a.stl", self.stl(self.CARES[:3])).stdout)
        text = "solid\n" + "".join("facet\n" + "".join("vertex %g %g %g\n" % self.P[i] for i in c) for c in self.CARES)
        self.assertEqual(self.mira("a.stl", text.encode()).returncode, 0)
        self.assertIn("No el puc llegir", self.mira("a.stl", b"hola").stderr)

    def mf(self, **fitxers):
        with tempfile.TemporaryDirectory() as d:
            f = pathlib.Path(d, "a.3mf")
            with zipfile.ZipFile(f, "w") as z:
                for nom, text in fitxers.items():
                    z.writestr(nom, text)
            return self.mira("a.3mf", f.read_bytes())

    def test_3mf(self):
        prusa, orca = "Metadata/Slic3r_PE.config", "Metadata/project_settings.config"
        net = self.mf(**{prusa: "; post_process = \n; layer_height = 0.2\n", orca: '{"post_process": [],\n"a": 1}'})
        self.assertEqual(net.returncode, 0, net.stdout)
        for nom, text, avis in ((prusa, "; post_process = /tmp/x.sh\n", "postprocessament"),
                                (orca, '{"post_process": [\n "/tmp/x.sh"\n]}', "postprocessament"),
                                ("../../.bashrc", "", "surt de la carpeta"), ("C:\\x", "", "surt de la carpeta")):
            r = self.mf(**{nom: text})
            self.assertEqual(r.returncode, 1, nom)
            self.assertIn(avis, r.stdout)


class Llicons(unittest.TestCase):
    def test_pseudonims(self):
        text = ("Failed password for invalid user joan from 9.9.9.9 from 1.2.3.4 port 22 ssh2\n"
                "SRV01 1.2.3.4:80 [2001:db8::5]:443 fe80::1 08:00:03 aa:bb:cc:dd:ee:ff Joan@x.cat ip:10.0.0.1. srv012\n")
        with tempfile.TemporaryDirectory() as d:
            taula = pathlib.Path(d, "t.json")
            r = fes(EX / "l08-pseudonims/pseudonimitza.py", "--nom", "srv01", "--taula", taula, entrada=text)
            self.assertEqual(r.stdout, "Failed password for invalid user USUARI-1 from IP-1 port 22 ssh2\n"
                             "NOM-1 IP-1:80 [IP-3]:443 IP-4 08:00:03 MAC-1 CORREU-1 ip:IP-2. srv012\n")
            self.assertEqual(taula.stat().st_mode & 0o777, 0o600)
            self.assertNotEqual(fes(EX / "l08-pseudonims/pseudonimitza.py", "--taula", taula).returncode, 0)

    def test_documents(self):
        guio = EX / "l09-documents/pregunta.py"
        self.assertIn("[1] copies.md · Conservació", fes(guio, "Quants dies es guarden les còpies?").stdout)
        self.assertIn("[1] acces-remot.md · SSH", fes(guio, "Es pot entrar per SSH com a root?").stdout)
        self.assertEqual(fes(guio, "Quin menú hi ha demà?", "--respon").stdout, "Els documents no en parlen.\n")
        self.assertIn("Cites vàlides", fes(guio, "Quants dies es guarden les còpies?", "--respon").stdout)



class Fonts(unittest.TestCase):
    def test_dominis(self):
        bons = fonts.llista("# nota\nollama.com\n\nx.github.io # web\n")
        self.assertTrue(fonts.acceptat("https://docs.ollama.com/gpu", bons))
        for dolent in ("https://ollama.com.exemple.net/", "https://malollama.com/", "https://y.github.io/", "https://ollama.com@mal.net/"):
            self.assertFalse(fonts.acceptat(dolent, bons), dolent)


if __name__ == "__main__":
    unittest.main(verbosity=1)
