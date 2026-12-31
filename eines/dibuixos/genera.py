"""Genera els dibuixos d'IA segura.

    python3 eines/dibuixos/genera.py    ->  docs/assets/images/*.svg

Els SVG es desen al repositori: el web no carrega cap script ni cap CDN.
Per canviar un dibuix, edita aquest fitxer i torna'l a executar; no retoquis
els SVG a mà. L'estil (estil.py) és el mateix que a MP07, MP08, MP14 i Al dia.
Ports i límits surten d'exemples/: si els canvies allà, canvia'ls també aquí.
"""
import pathlib
from estil import *

VERD, VERD_C, GROC, GROC_C = "#2e7d32", "#e3f3e4", "#8a6100", "#fff3cd"


def nota(d, y, *linies):
    d.caixa(28, y, 744, 18 + 22 * len(linies), GRIS_C, VORA, 8)
    for i, l in enumerate(linies):
        d.text(44, y + 24 + i * 22, l, 14, anc="start")


def bloc(d, x, y, w, h, titol, linies=(), color=TEAL, fons=TEAL_C, mida=15):
    """Caixa amb un títol i línies centrades."""
    d.caixa(x, y, w, h, fons, color, 9, 1.6)
    y0 = y + h / 2 + 5 - len(linies) * 9.5
    d.text(x + w / 2, y0, titol, mida, color, pes=700)
    for i, l in enumerate(linies):
        d.text(x + w / 2, y0 + 20 + i * 18, l, 13, TINTA)


def cami_dades():
    d = Dibuix("cami-dades", 372, "On va el que escrius?",
        "Amb un model local, la pregunta i la resposta no surten de l'equip. Amb un servei al núvol, el text viatja xifrat fins a una altra empresa, que el pot guardar, fer servir per entrenar o passar a subencarregats segons el compte i el contracte.")
    d.text(28, 76, "En local", 16, VERD, "start", 700)
    d.caixa(28, 86, 744, 84, VERD_C, VERD, 10, 1.5, "6 4")
    d.pc(82, 126); bloc(d, 220, 102, 170, 52, "Programa", ("127.0.0.1",), VERD, FONS)
    bloc(d, 500, 102, 170, 52, "Model", ("un fitxer al disc",), VERD, FONS)
    d.linia([(112, 128), (216, 128)], VERD, 2.5, doble=True); d.linia([(394, 128), (496, 128)], VERD, 2.5, doble=True)
    d.text(28, 200, "Al núvol", 16, TARONJA, "start", 700)
    d.pc(82, 254); d.text(82, 294, "el teu equip", 13)
    d.linia([(112, 254), (262, 254)], TARONJA, 2.5, doble=True); d.text(187, 244, "xifrat", 13, TARONJA, pes=600)
    d.caixa(268, 208, 504, 96, TARONJA_C, TARONJA, 10, 1.5)
    d.text(520, 230, "Una altra empresa", 15, TARONJA, pes=700)
    for i, (a, b) in enumerate((("Es guarda?", "quant de temps"), ("Entrena?", "segons el compte"), ("Qui més hi entra?", "subencarregats"))):
        bloc(d, 280 + i * 162, 240, 154, 54, a, (b,), TARONJA, FONS, 14)
    nota(d, 318, "Xifrat vol dir que ningú no ho llegeix pel camí. L'empresa que ho rep, sí que ho pot llegir.")
    return d


def semafor():
    d = Dibuix("semafor-dades", 322, "Abans d'escriure: quin color té?",
        "Verd: documentació pública i dades inventades, a qualsevol eina autoritzada. Groc: configuracions del laboratori sense noms ni claus, a la IA local o amb contracte del centre. Vermell: contrasenyes, dades d'alumnes, veu i cara de persones reals, a cap IA.")
    files = (("VERD", VERD, VERD_C, "Documentació pública · dades inventades", "codi propi sense secrets", "Qualsevol eina", "autoritzada"),
             ("GROC", GROC, GROC_C, "Configuracions i registres del laboratori", "sense noms, IP públiques ni claus", "IA local", "o contracte del centre"),
             ("VERMELL", VERMELL, VERMELL_C, "Contrasenyes · dades d'alumnes · xarxa real", "veu i cara de persones · empresa de l'estada", "Cap IA", ""))
    for i, (n, c, f, a, b, e, g) in enumerate(files):
        y = 60 + i * 68
        d.caixa(28, y, 744, 60, f, c, 9, 1.5)
        d._(f'<circle cx="62" cy="{y+30}" r="17" fill="{c}"/>'); d.text(92, y + 35, n, 15, c, "start", 700)
        d.text(190, y + 26, a, 14, anc="start"); d.text(190, y + 46, b, 14, anc="start")
        d.linia([(516, y + 30), (552, y + 30)], c, 2.5, fletxa=True)
        d.text(660, y + (26 if g else 35), e, 15, c, pes=700)
        if g: d.text(660, y + 46, g, 13)
    nota(d, 270, "En cas de dubte, puja un color: el que és groc es tracta com a vermell.")
    return d


def servidor():
    d = Dibuix("servidor-bastionat", 372, "Ollama no surt mai a la xarxa",
        "Els clients del grup entren per Nginx al port 8443 amb TLS i contrasenya. Nginx només deixa passar tres rutes cap a Ollama, que escolta a 127.0.0.1, port 11434. Un accés directe al port 11434 des de la xarxa falla.")
    d.pc(82, 130); d.text(82, 172, "client", 14, pes=600); d.text(82, 190, "192.168.150.0/24", 12, mono=True)
    d.caixa(250, 60, 522, 238, GRIS_C, SUAU, 12, 1.6, "6 4"); d.text(511, 82, "Servidor · Ubuntu 26.04", 14, SUAU, pes=700)
    d.linia([(116, 130), (272, 130)], TEAL, 3, fletxa=True); d.text(182, 120, "TLS 8443", 14, TEAL, pes=700)
    d.caixa(276, 94, 216, 192, TEAL_C, TEAL, 10, 1.8); d.text(384, 118, "Nginx", 17, TEAL, pes=700)
    for i, l in enumerate(("només la xarxa del grup", "contrasenya", "30 peticions per minut", "llista blanca:")):
        d.text(384, 142 + i * 20, l, 13)
    for i, l in enumerate(("/api/chat", "/api/tags", "/api/version")):
        d.text(384, 222 + i * 19, l, 13, TEAL, pes=600, mono=True)
    d.linia([(494, 170), (566, 170)], TEAL, 3, fletxa=True)
    d.caixa(570, 120, 184, 100, FONS, TINTA, 10, 1.8); d.text(662, 154, "Ollama", 17, pes=700)
    d.text(662, 178, "127.0.0.1:11434", 14, mono=True); d.text(662, 200, "no té contrasenya", 13, VERMELL, pes=600)
    d.linia([(82, 200), (82, 264), (226, 264)], VERMELL, 2.5, "7 5", fletxa=True)
    d.text(154, 254, "directe a 11434", 13, VERMELL, pes=600)
    d._(f'<circle cx="244" cy="264" r="13" fill="{VERMELL}"/><path d="M239 259l10 10m0-10l-10 10" stroke="#fff" stroke-width="3" stroke-linecap="round"/>')
    nota(d, 312, "L'evidència del laboratori és la línia vermella: comprovar des del client que allò que ha de fallar, falla.")
    return d


def openwebui():
    d = Dibuix("cadena-openwebui", 246, "Quatre peces, i cada una fa una sola cosa",
        "El navegador entra a Nginx per TLS al port 8444. Nginx parla amb Open WebUI a 127.0.0.1, port 3000. Open WebUI parla amb Ollama per una xarxa interna sense ports ni sortida a Internet.")
    p = (("Navegador", ("de l'alumne",), TINTA, GRIS_C), ("Nginx", ("xarxa del grup", "TLS"), TEAL, TEAL_C), ("Open WebUI", ("comptes", "i registre"), BLAU, BLAU_C), ("Ollama", ("cap port", "cap sortida"), LILA, LILA_C))
    for i, (a, b, c, f) in enumerate(p):
        x = 28 + i * 204; bloc(d, x, 96, 132, 78, a, b, c, f, 16)
        if i < 3: d.linia([(x + 134, 135), (x + 201, 135)], TINTA, 2.5, fletxa=True)
    for x, a, b in ((196, "TLS", "8444"), (400, "127.0.0.1", "3000"), (604, "xarxa", "interna")):
        d.text(x, 70, a, 13, SUAU, pes=600); d.text(x, 87, b, 13, SUAU, pes=600)
    nota(d, 190, "Si algú arriba a Open WebUI o a Ollama sense passar per Nginx, el muntatge no està bé.")
    return d


def rag():
    d = Dibuix("rag", 300, "Primer buscar, després respondre",
        "La pregunta es busca als documents. Si no hi ha cap fragment, es respon que els documents no en parlen, sense cridar el model. Si n'hi ha, el model respon amb fins a tres fragments i cites, i la persona obre la cita.")
    p = (("Pregunta", (), TINTA, GRIS_C), ("Cerca", ("als documents",), TEAL, TEAL_C), ("Fragments", ("3 com a màxim",), TEAL, TEAL_C), ("Model", ("només amb això",), LILA, LILA_C), ("Resposta", ("amb cites",), BLAU, BLAU_C))
    for i, (a, b, c, f) in enumerate(p):
        x = 28 + i * 153; bloc(d, x, 64, 132, 62, a, b, c, f)
        if i < 4: d.linia([(x + 134, 95), (x + 151, 95)], TINTA, 2.5, fletxa=True)
    d.linia([(247, 128), (247, 188)], VERMELL, 2.5, fletxa=True); d.text(258, 162, "no troba res", 13, VERMELL, "start", 600)
    bloc(d, 137, 192, 220, 38, "«Els documents no en parlen»", (), VERMELL, VERMELL_C, 14)
    d.linia([(706, 128), (706, 188)], VERD, 2.5, fletxa=True)
    bloc(d, 560, 192, 212, 38, "Tu obres la cita", (), VERD, VERD_C)
    nota(d, 246, "El camí vermell no passa pel model: si no hi ha fragments, no s'ha pogut inventar res.")
    return d


def tres():
    d = Dibuix("tres-condicions", 336, "Un assistent és perillós quan té les tres coses",
        "Dades privades, contingut de tercers i una manera d'enviar informació a fora. Amb totes tres, un document amb ordres pot fer sortir dades. Si se'n treu una, l'atac perd la major part de la força.")
    p = (("Dades privades", "correu, fitxers, clients", TARONJA, TARONJA_C), ("Text de tercers", "PDF, webs, correus rebuts", LILA, LILA_C), ("Una sortida", "enviar, publicar, obrir enllaços", BLAU, BLAU_C))
    for i, (a, b, c, f) in enumerate(p):
        x = 28 + i * 256; bloc(d, x, 64, 232, 66, a, (b,), c, f, 16); d.numero(x + 18, 64, i + 1, c)
        d.linia([(x + 116, 132), (x + 116, 156), (400, 156), (400, 176)] if i != 1 else [(400, 132), (400, 176)], SUAU, 2.2, fletxa=i == 1)
    d.text(272, 102, "+", 24, SUAU, pes=700); d.text(528, 102, "+", 24, SUAU, pes=700)
    bloc(d, 200, 180, 400, 58, "Un document amb ordres pot fer sortir dades", ("i la víctima no veu l'atac",), VERMELL, VERMELL_C)
    nota(d, 254, "Treu-ne una. Exemples: que no llegeixi correus de fora, que no vegi les dades dels clients,", "o que cada enviament l'aprovi una persona que llegeix què s'envia.")
    return d


def origen():
    d = Dibuix("marques-origen", 392, "Què queda de la marca quan el fitxer circula?",
        "C2PA és una fitxa signada: es veu al fitxer original, però es perd amb una captura de pantalla. SynthID és una marca invisible pensada per resistir canvis, però no sempre. L'etiqueta visible es pot retallar. Si no es troba cap marca, no se sap si és real.")
    cols = ((330, "Fitxer original"), (500, "Captura de pantalla"), (680, "Retallat"))
    for x, t in cols: d.text(x, 76, t, 14, SUAU, pes=700)
    S, Q, N = ("Hi és", VERD, VERD_C), ("Potser", GROC, GROC_C), ("Es perd", VERMELL, VERMELL_C)
    files = (("C2PA", "fitxa signada", (S, N, Q)), ("SynthID", "marca invisible", (S, Q, Q)), ("Etiqueta visible", "«fet amb IA»", (S, S, N)))
    for i, (a, b, r) in enumerate(files):
        y = 90 + i * 60
        d.caixa(28, y, 744, 52, GRIS_C, VORA, 8); d.text(44, y + 23, a, 15, anc="start", pes=700); d.text(44, y + 41, b, 13, SUAU, "start")
        for (x, _), (t, c, f) in zip(cols, r):
            d.caixa(x - 58, y + 11, 116, 30, f, c, 6, 1.4); d.text(x, y + 31, t, 14, c, pes=700)
    bloc(d, 28, 278, 364, 44, "La marca diu que hi ha IA  →  n'hi ha", (), VERD, VERD_C, 14)
    bloc(d, 408, 278, 364, 44, "No hi ha cap marca  →  no se sap", (), VERMELL, VERMELL_C, 14)
    nota(d, 338, "Molts generadors no marquen res. Un verificador no pot certificar mai que una imatge és real.")
    return d


def lab6():
    d = Dibuix("lab6-cadena", 318, "Tot passa dins del teu equip",
        "El text es converteix en veu amb Piper. De la veu en surten dues versions, neta i amb soroll. Whisper transcriu totes dues i el guió de mesura compara cada transcripció amb el text original.")
    bloc(d, 28, 108, 112, 62, "Text", ("original",), TINTA, GRIS_C)
    bloc(d, 172, 108, 112, 62, "Piper", ("fa la veu",), TEAL, TEAL_C)
    bloc(d, 326, 66, 130, 56, "Àudio net", (), BLAU, BLAU_C); bloc(d, 326, 156, 130, 56, "Amb soroll", (), TARONJA, TARONJA_C)
    bloc(d, 498, 108, 112, 62, "Whisper", ("transcriu",), LILA, LILA_C)
    bloc(d, 652, 108, 120, 62, "Mesura", ("errors i idees",), VERD, VERD_C)
    d.linia([(142, 139), (169, 139)], TINTA, 2.5, fletxa=True)
    for y in (94, 184):
        d.linia([(286, 139), (304, 139), (304, y), (323, y)], TINTA, 2.5, fletxa=True)
        d.linia([(458, y), (476, y), (476, 139), (495, 139)], TINTA, 2.5, fletxa=True)
    d.linia([(612, 139), (649, 139)], TINTA, 2.5, fletxa=True)
    d.linia([(84, 172), (84, 236), (712, 236), (712, 174)], VERD, 2.2, "6 4", fletxa=True); d.text(400, 254, "es compara amb l'original", 13, VERD, pes=600)
    nota(d, 266, "Un 99 % d'encert pot amagar un «no» perdut. Per això es miren també les idees clau.")
    return d


def imatge_peca():
    d = Dibuix("imatge-a-peca", 286, "De la foto a la peça",
        "Cinc passos: imatge, model fet per la IA, revisió, laminador i impressora. A sota, el risc de cada pas: drets de la imatge, la IA inventa el darrere i la mida, comprovar mides i malla, un 3MF d'un desconegut pot portar ordres, i no deixar la impressora sola.")
    p = (("Imatge", TINTA, GRIS_C, "Tens drets?", "Hi surt algú?"), ("Model 3D", LILA, LILA_C, "Inventa el darrere", "i la mida"), ("Revisió", VERD, VERD_C, "Mides en mm", "i malla tancada"),
         ("Laminador", TARONJA, TARONJA_C, "Un 3MF pot", "portar ordres"), ("Impressora", BLAU, BLAU_C, "No es deixa sola", "ni a Internet"))
    for i, (a, c, f, t, u) in enumerate(p):
        x = 28 + i * 153; bloc(d, x, 78, 132, 52, a, (), c, f, 16); d.numero(x + 66, 78, i + 1, c)
        if i < 4: d.linia([(x + 134, 104), (x + 151, 104)], TINTA, 2.5, fletxa=True)
        d.linia([(x + 66, 132), (x + 66, 156)], c, 1.8, "4 4"); d.text(x + 66, 176, t, 14, c, pes=600); d.text(x + 66, 196, u, 14, c, pes=600)
    nota(d, 218, "La IA només fa el pas 2. Si la peça ha d'encaixar, canvia'l per un disseny CAD amb mides reals.")
    return d


def ia_maquina():
    d = Dibuix("ia-a-maquina", 322, "La IA proposa, una persona ho posa en marxa",
        "La IA local envia una proposta a un programa que comprova una llista blanca i uns límits. Una persona l'aprova. Només llavors arriba a la impressora o al robot, que és en una xarxa sense Internet i té una aturada física.")
    bloc(d, 28, 96, 138, 76, "IA local", ("fa l'esborrany",), LILA, LILA_C, 16)
    bloc(d, 206, 96, 154, 76, "Programa", ("llista blanca", "i límits"), TEAL, TEAL_C, 16)
    bloc(d, 400, 96, 138, 76, "Persona", ("ho llegeix", "i ho aprova"), VERD, VERD_C, 16)
    d.caixa(578, 62, 194, 178, GRIS_C, SUAU, 12, 1.6, "6 4"); d.text(675, 84, "xarxa sense Internet", 13, SUAU, pes=700)
    bloc(d, 594, 96, 162, 76, "Impressora o robot", ("API local",), BLAU, BLAU_C)
    for x in (168, 362, 540): d.linia([(x, 134), (x + (35 if x < 500 else 51), 134)], TINTA, 2.5, fletxa=True)
    bloc(d, 594, 188, 162, 38, "Aturada física", (), VERMELL, VERMELL_C)
    d.linia([(97, 174), (97, 214), (548, 214)], VERMELL, 2.5, "7 5", fletxa=True); d.text(322, 204, "directament, no", 14, VERMELL, pes=600)
    d._(f'<circle cx="564" cy="214" r="13" fill="{VERMELL}"/><path d="M559 209l10 10m0-10l-10 10" stroke="#fff" stroke-width="3" stroke-linecap="round"/>')
    nota(d, 256, "La clau de la màquina la té el programa, no el model. L'aturada funciona encara que falli tota la resta.")
    return d


def ulleres():
    d = Dibuix("ulleres-camera", 316, "Qui ha dit que sí?",
        "Qui porta les ulleres ha acceptat les condicions. La càmera grava també qui passa pel davant, que no ha acceptat res. Les imatges van al mòbil i, si la IA és al núvol, al fabricant.")
    bloc(d, 28, 66, 176, 62, "Qui les porta", ("ha acceptat les condicions",), VERD, VERD_C)
    bloc(d, 28, 162, 176, 62, "Qui passa pel davant", ("no ha acceptat res",), VERMELL, VERMELL_C)
    bloc(d, 268, 110, 140, 70, "Ulleres", ("càmera", "i micròfon"), TINTA, GRIS_C)
    bloc(d, 460, 110, 120, 70, "Mòbil", ("còpia de les", "imatges"), BLAU, BLAU_C)
    bloc(d, 632, 110, 140, 70, "Fabricant", ("si la IA és", "al núvol"), TARONJA, TARONJA_C)
    d.linia([(206, 97), (236, 97), (236, 134), (265, 134)], VERD, 2.5, fletxa=True)
    d.linia([(206, 193), (236, 193), (236, 158), (265, 158)], VERMELL, 2.5, "7 5", fletxa=True)
    d.linia([(410, 145), (457, 145)], TINTA, 2.5, fletxa=True); d.linia([(582, 145), (629, 145)], TINTA, 2.5, fletxa=True)
    nota(d, 240, "Un llum encès avisa, però no és un permís. A un centre amb menors, ulleres amb càmera, no.")
    return d


if __name__ == "__main__":
    out = pathlib.Path(__file__).resolve().parents[2] / "docs/assets/images"
    out.mkdir(parents=True, exist_ok=True)
    for f in (cami_dades, semafor, servidor, openwebui, rag, tres, origen, lab6, imatge_peca, ia_maquina, ulleres):
        d = f()
        (out / f"{d.nom}.svg").write_text(d.svg(), encoding="utf-8")
