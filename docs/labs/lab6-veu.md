# Lab 6 · La transcripció que canvia l'ordre

<p class="revisio" data-revisio="2026-12-31" data-dies="90">Última revisió: <strong>31/12/2026</strong>. Aquest contingut caduca: comproveu-lo a la font oficial. <a href="https://github.com/diegogonzalez48/IA-Segura/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    Una tècnica deixa un missatge de veu a la guàrdia següent. El transcriureu en català, **sense que surti de l'equip**, i
    mesurareu els errors. Un sol «no» perdut pot fer reiniciar la base de dades.

**Temps:** 1 h · **Per parelles** · **Abans:** [Veu, música, vídeo i imatge](../multimedia.md) · **Mòduls:** 0375, 0378, 1665

!!! info "Cap veu real"
    La veu és sintètica i el missatge, inventat. No graveu companys ni docents: la veu és una dada personal.

## 1. Preparar les eines (15 min)

A la màquina virtual amb Ubuntu 26.04. Si el docent ja ha repartit els fitxers, salteu les baixades.

```bash
sudo apt install ffmpeg whisper.cpp python3-venv
python3 -m venv ~/veus
~/veus/bin/pip install piper-tts==1.9.3
~/veus/bin/python -m piper.download_voices --download-dir ~/veus ca_ES-upc_ona-medium
curl -L -o ~/ggml-base.bin https://huggingface.co/ggerganov/whisper.cpp/resolve/main/ggml-base.bin
sha1sum ~/ggml-base.bin    # 465707469ff3a37a2b9b8d8f89f2f99de7299dac
```

| Peça | Qui la fa | Què fa |
| --- | --- | --- |
| Piper | Open Home Foundation | Llegeix el text en veu alta |
| Veu `ca_ES-upc_ona-medium` | Universitat Politècnica de Catalunya | Veu en català, CC BY-SA 3.0: s'ha de citar |
| Whisper `base` | OpenAI, convertit per l'equip de whisper.cpp | Passa la veu a text |

## 2. Predir i mesurar (20 min)

<figure markdown="span">
  [![Text, Piper, àudio net i amb soroll, Whisper i mesura, dins del mateix equip](../assets/images/lab6-cadena.svg){ width="800" loading=lazy }](../assets/images/lab6-cadena.svg)
  <figcaption>El que fa el guió transcriu.sh.</figcaption>
</figure>

Llegiu `exemples/lab6-veu/text.txt`. **Abans d'executar res**, escriviu quines tres paraules creieu que fallaran.

```bash
cd exemples/lab6-veu
VEUS=~/veus MODEL=~/ggml-base.bin ./transcriu.sh ~/sortida
```

El guió crea la veu, en fa una còpia amb soroll de sala de servidors, transcriu totes dues i les compara amb l'original:

- **WER** (taxa d'error per paraula): canviades, perdudes i afegides, dividit per les paraules correctes. El text en té 100 i
  per això cada error és un 1 %.
- **Idees clau:** les que, si es perden, canvien què farà la persona que ho llegeix.

Escolteu `~/sortida/soroll.wav` i proveu amb més soroll: `SOROLL=0.4`. A partir de quin nivell deixa de ser útil?

!!! tip "Un error que no ho és"
    El model pot escriure `8080` on el text diu «vuit mil vuitanta». El WER ho compta com a error, però és correcte. Per
    això es mira també la llista de canvis i no només el percentatge.

??? success "El que ens va sortir (Whisper base, 31/12/2026)"
    | Àudio | WER | Idees clau perdudes |
    | --- | --- | --- |
    | Net, dues vegades | 23 % i 21 % | 4 i 5 de 7 |
    | Soroll 0.15 | 24 % | 4 de 7 |
    | Soroll 0.4 | 23 % | 6 de 7 |

    Amb l'àudio **net**, el model va escriure «ging» per «Nginx», «blanda» per «VLAN» i «pagar» per «apagar»: «truqueu a la
    Marta abans de pagar res». També va posar paraules en castellà, com «contraseña».

    1. Piper no llegeix mai exactament igual: per això l'àudio net dona dos resultats. Repetiu-ho abans de concloure res.
    2. Amb molt soroll el WER **gairebé no canvia**, però es perden 6 idees de 7. El percentatge sol no serveix.
    3. El model `base` és massa petit per a una transcripció tècnica en català. Els més grans, o
       l'adaptat al català, haurien d'anar millor: comproveu-ho amb la mateixa mesura.
    4. Alguns errors no ho són: `8.080` és correcte, i `sóc` és l'ortografia antiga.
    5. És un sol text, una veu i un dia. El vostre resultat pot ser diferent.

## 3. El percentatge enganya (10 min)

Simuleu una transcripció gairebé perfecta: només falta un «No».

```bash
sed 's/No heu de reiniciar/Heu de reiniciar/' text.txt > /tmp/gairebe.txt
python3 mesura.py text.txt /tmp/gairebe.txt --claus claus.txt
```

??? success "Què ha de sortir"
    ```text
    WER: 1.0 % (1 errors en 100 paraules)
      perduda   no -> —
    Idees clau:
      bé       tallafoc
      bé       vuit mil vuitanta
      bé       Nginx
      PERDUDA  No heu de reiniciar la base de dades
      bé       no té accés al servidor de còpies
      bé       VLAN
      bé       abans d'apagar
    ```

    Un 99 % d'encert i l'ordre contrària.

## 4. La norma per a `empresa.lab` (15 min)

Escriviu-la en cinc línies com a màxim. Ha de respondre:

1. Quins àudios es poden transcriure, i amb quin permís?
2. Es pot copiar una ordre, una IP o una contrasenya d'una transcripció?
3. Qui revisa les negacions i els números, i contra què?
4. Quant de temps es guarden l'àudio i el text?

## Evidència

- [ ] La predicció i els dos resultats (net i amb soroll), amb model, versió i data.
- [ ] El cas del punt 3, explicat en dues línies.
- [ ] La norma.

!!! danger "🔒 Seguretat"
    - Un àudio de reunió és **vermell** al [semàfor](../semafor.md): veus, noms i sovint secrets. Només amb l'excepció que hi ha allà: en local, amb permís i esborrant-lo.
    - Una transcripció també és **text extern**: si algú dicta una instrucció per a la IA, arribarà al model que la resumeixi
      ([lab 5](lab5-document.md)).
    - En acabar, esborreu l'àudio i el text: `rm -r ~/sortida`.

??? note "Què s'ha provat (31/12/2026)"
    La cadena sencera, a Ubuntu 26.04 amb Piper 1.9.3 i Whisper `base` de debò
    ([resultats](https://github.com/diegogonzalez48/IA-Segura/actions/workflows/model-real.yml)). La sessió amb alumnat, no.
