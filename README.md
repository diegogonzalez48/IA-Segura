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
| Comparatives | [Núvol](docs/nuvol.md), [local](docs/local.md), [models oficials](docs/models.md), [fallades greus](docs/fallades.md) |
| El curs | [Temari](docs/temari.md), [laboratoris](docs/laboratoris.md), [idees per mòdul](docs/moduls.md) |
| Normativa | [Normativa i avaluació](docs/normativa.md), [marc educatiu català](docs/marc-educatiu.md) |

**Estat:** les lliçons són un programa sense desenvolupar i els laboratoris **no s'han provat**.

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
| Fallades i versions mínimes | 30 dies, i abans de cada laboratori |
| Núvol, local, models, laboratoris i normativa | 90 dies |
| Problemes | 180 dies |
| Semàfor, temari i idees per mòdul | 365 dies |

| Component | Versió fixada | Fi de suport |
| --- | --- | --- |
| Zensical | 0.1.6 (beta, MIT) | — |
| Python (CI) | 3.14 | 31/10/2030 |
| Runner | `ubuntu-26.04` | 29/05/2031 |
| Actions | fixades per SHA | Node 24: 30/04/2028 |

- `recordatori.yml`: obre una incidència l'1 de cada mes amb les pàgines per revisar. GitHub atura les tasques programades
  dels repositoris públics amb 60 dies sense activitat; l'avís vermell del web funciona igualment.
- `auditoria.yml`: `pip-audit`, dates de revisió i enllaços (lychee).
- Dependabot, cada dilluns. Cal activar les alertes i el *secret scanning* a *Settings → Advanced Security*.

Contingut: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.ca).
