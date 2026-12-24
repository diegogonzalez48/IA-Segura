# Lab 1 · Comparativa a cegues

<p class="revisio" data-revisio="2026-12-24" data-dies="90">Última revisió: <strong>24/12/2026</strong>. Aquest contingut caduca: comproveu-lo a la font oficial. <a href="https://github.com/diegogonzalez48/IA-Segura/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    Deu tasques d'ASIX, dues o més eines i un company que puntua **sense saber qui ha respost**. Al final, una recomanació
    raonada per a `empresa.lab`, amb números vostres.

**Temps:** 2 h · **Grups de 2 parelles** · **Abans:** [L2](../l02-comparar.md) i [L4](../l04-ia-local.md) · **Mòduls:** tots

| Fase | Temps | Qui |
| --- | --- | --- |
| Preparar les respostes | 30 min | Cada parella |
| Puntuar les de l'altra parella | 40 min | Cada parella |
| Destapar i analitzar | 25 min | Tot el grup |
| Recomanació | 25 min | Cada parella |

## 1. Preparar

Amb dos models locals:

```bash
cd exemples/lab1-comparativa
ollama pull granite4.2:3b && ollama pull qwen3.5:4b      # o els que hagi repartit el docent
python3 comparativa.py prepara --model granite4.2:3b --model qwen3.5:4b
```

Això crea la carpeta `resultats` amb tres fitxers: `cegues.md`, `puntuacio.csv` i `clau.json`. **No obriu la clau.**

??? info "Afegir-hi una eina al núvol autoritzada pel centre"
    Feu cada pregunta de [`tasques.json`](https://github.com/diegogonzalez48/IA-Segura/blob/main/exemples/lab1-comparativa/tasques.json)
    en un xat nou, amb el compte del centre, i deseu les respostes en un JSON: `{"t01": "…", "t02": "…"}`. Després:
    `python3 comparativa.py prepara --model granite4.2:3b --extern eina.json`. El nom del fitxer serà el nom de l'eina.
    Si el centre no n'ha autoritzat cap, el laboratori es fa sencer en local.

## 2. Puntuar a cegues

Passeu `cegues.md` i `puntuacio.csv` a l'altra parella (**no** la clau). Els criteris són a `tasques.json`: llegiu-los abans
que les respostes.

| Columna | Valors |
| --- | --- |
| `correccio_0_2` | 0 malament o inventat · 1 a mitges · 2 correcte |
| `claredat_0_1` | 0 confús o en mal català · 1 s'entén |

Davant d'un dubte, es comprova a `man`, a la documentació o a la MV. **No val preguntar-ho a cap IA.**

## 3. Destapar

```bash
python3 comparativa.py resultats
```

```text
| Eina | Correcció | Claredat | Segons per resposta |
| --- | --- | --- | --- |
| …    | …/20      | …/10     | …                   |
```

## El que ens va sortir a nosaltres

El 24/12/2026, en una màquina de 4 nuclis sense gràfica. **No és cap rànquing**: són exemples del que trobareu.

| Tasca | Resposta | Realitat |
| --- | --- | --- |
| Equips en una `/26` | Granite: «caben 64 equips», i la difusió és la `.0` | 62 equips, difusió `.63`. Qwen ho va encertar |
| Permisos 640 | Granite: el grup no pot llegir. Qwen: tothom pot llegir | El grup llegeix, la resta res. **Tots dos s'equivoquen**, en sentits contraris |
| Opció de `tar` per a l'espai | Tots dos: no n'hi ha cap | Correcte: no van caure a la trampa. En una altra prova, però, Granite va afegir que `rsync` té `--check`, i no existeix |
| SSH sense rsyslog | Granite: a `/var/log/auth.log`. Qwen: amb `dmesg` | Amb `journalctl`. Cap dels dos no ho va dir |

El temps mitjà va ser d'uns 16 segons per resposta amb Granite i uns 19 amb Qwen.

## Evidència

- [ ] La taula de resultats i `puntuacio.csv`.
- [ ] Dues respostes **falses que sonen bé**, amb la font oficial que les desmenteix.
- [ ] Una recomanació de mitja pàgina per a `empresa.lab`: dades, qualitat, temps, cost i un risc.
- [ ] Què canviaríeu de la prova per refiar-vos-en més.

??? note "Què s'ha provat (24/12/2026)"
    El guió, amb Ollama 0.40.25 i els dos models, i amb una eina externa simulada. La sessió amb alumnat, no.
