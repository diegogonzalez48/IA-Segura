# IA segura

**🌐 Web: <https://diegogonzalez48.github.io/IA-Segura/>**

Curs transversal per comparar, muntar i qüestionar eines d'**intel·ligència artificial**, al núvol i en local, amb criteri
de seguretat. CFGS ASIX, perfil professional en ciberseguretat.

> **Ús sota la vostra responsabilitat.** Material educatiu, ofert tal com és i sense cap garantia. L'autor no es fa
> responsable, en la mesura que ho permet la llei, dels danys, pèrdues de dades, costos o sancions que se'n puguin
> derivar. Esmentar una eina no és recomanar-la ni autoritzar-la. [Avís complet](docs/responsabilitat.md).

> **Aquest contingut caduca.** Dades consultades el 24/12/2026. Si no coincideixen amb la font oficial, val la font
> oficial.

| Part | Contingut |
| --- | --- |
| Abans de començar | [Semàfor de dades](docs/semafor.md), [problemes](docs/problemes.md) |
| Comparatives | [Empreses i webs oficials](docs/fabricants.md), [Núvol](docs/nuvol.md), [local](docs/local.md), [models oficials](docs/models.md), [veu, música, vídeo i imatge](docs/multimedia.md), [3D](docs/imatge-3d.md), [avisos dels models](docs/avisos.md), [maquinari](docs/maquinari.md), [realitat augmentada](docs/realitat.md), [altres usos](docs/altres-usos.md), [fallades greus](docs/fallades.md) |
| [L0–L12](docs/temari.md) | Què és un model, dades, comparar, verificar, IA local, codi, registres, documents, atacs, agents i marc legal |
| [Labs 1–6](docs/laboratoris.md) | Comparativa a cegues, servidor bastionat, paquet fantasma, regles contra IA, injecció indirecta, transcripció en català |
| Per saber-ne més | [Bibliografia, webs i vídeos](docs/bibliografia.md), [cursos i certificacions](docs/certificacions.md) |
| Per al docent | [Idees per mòdul](docs/moduls.md), [plantilles](docs/plantilles.md) |
| Normativa | [Normativa i avaluació](docs/normativa.md), [marc educatiu català](docs/marc-educatiu.md) |

## Proves

```bash
python3 proves/prova_exemples.py      # els guions, amb un Ollama de mentida
proves/prova-servidor.sh              # el Nginx del lab 2 (cal tenir Nginx i el port 11434 lliure)
```

**Provat el 24/12/2026** a Ubuntu 26.04 amb Ollama 0.40.25, `granite4.2:3b` i `qwen3.5:4b`. **No provat:** la cadena
sencera d'Open WebUI amb Nginx, el lab 2 amb dues màquines i tallafoc, i les sessions amb alumnat. Detall a
[Laboratoris](docs/laboratoris.md#que-sha-provat-i-que-no).

`exemples/lab3-paquet/generat.sh` és **insegur a propòsit**: és per llegir-lo.

## Dibuixos

`python3 eines/dibuixos/genera.py` els torna a crear a `docs/assets/images/`. No es retoquen a mà. L'estil (`estil.py`) és el
mateix que a MP07, MP08, MP14 i Al dia.

## Web

Es genera amb [Zensical](https://zensical.org/) a partir de `mkdocs.yml` i es publica a GitHub Pages amb cada `push` a
`main`. La primera vegada: **Settings → Pages → Build and deployment → Source: GitHub Actions**.

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install --require-hashes -r requirements.txt
zensical serve          # http://127.0.0.1:8000
```

## Manteniment

Quan reviseu una pàgina, canvieu-ne **les dues dates** (`data-revisio` i el text visible) i afegiu una línia a
[canvis.md](docs/canvis.md). `python3 proves/revisions.py` mostra què ha caducat.

| Contingut | Termini |
| --- | --- |
| Fallades, L4, L6 i lab 2 (versions) | 30 dies, i abans de cada laboratori |
| Núvol, local, models, fabricants, certificacions, laboratoris, normativa i la majoria de lliçons | 90 dies |
| Problemes, L2, L3, L7, L9, lab 3 i bibliografia | 180 dies |
| Semàfor, temari, L0, plantilles i idees per mòdul | 365 dies |

| Component | Versió fixada | Fi de suport |
| --- | --- | --- |
| Zensical | 0.1.8 (beta, MIT) | — |
| Python (CI) | 3.14 | 31/10/2030 |
| Runner | `ubuntu-26.04` | 29/05/2031 |
| Actions | fixades per SHA | Node 24: 30/04/2028 |

- `recordatori.yml`: obre una incidència l'1 de cada mes amb les pàgines per revisar. GitHub atura les tasques programades
  dels repositoris públics amb 60 dies sense activitat; l'avís vermell del web funciona igualment.
- `exemples.yml`: guions, Nginx i ShellCheck, a cada canvi i cada mes.
- `model-real.yml`: executa els laboratoris amb Ollama i dos models petits. Quan actualitzeu Ollama, canvieu-hi la versió, i
  també a la L4, a la L6 i a `compose.yaml`.
- `dominis.yml`: cada setmana, si algun domini recomanat ha canviat de propietari o redirigeix a un altre.
- `mcp.yml`: cada mes, si la demostració de la L11 encara funciona.
- `auditoria.yml`: `pip-audit`, dates de revisió i enllaços (lychee).
- Dependabot, cada dilluns. Cal activar les alertes i el *secret scanning* a *Settings → Advanced Security*.

Contingut: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.ca).
