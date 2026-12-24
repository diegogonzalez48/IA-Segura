# L7 · Codi generat

<p class="revisio" data-revisio="2026-12-24" data-dies="180">Última revisió: <strong>24/12/2026</strong>. Aquest contingut caduca: comproveu-lo a la font oficial. <a href="https://github.com/diegogonzalez48/IA-Segura/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    El codi d'una IA és el codi d'**un desconegut**: pot funcionar i ser perillós alhora. Es revisa com una aportació
    externa: què instal·la, què esborra, on van les claus i què passa quan alguna cosa falla.

!!! info "Abans d'aquesta lliçó"
    Cal saber llegir un guió: [Bash segur](https://diegogonzalez48.github.io/Bash-Segur/) o
    PowerShell. Les orientacions del Departament no recomanen la IA quan no es té prou base per validar la resposta
    (OIA-28). Per això el **primer intent és teu**, i la IA ve després.

## Els sis punts de la revisió

| Mira… | Senyal d'alarma |
| --- | --- |
| **Què instal·la** | Un paquet que no coneixes. Potser no existeix, o l'ha registrat algú amb mala intenció |
| **Què esborra** | Un `rm -r` abans de comprovar que la còpia és bona |
| **Les claus** | Escrites al codi o passades com a argument |
| **Les comprovacions desactivades** | `curl -k`, `verify=False`, `--force`, `chmod 777`, `setenforce 0` |
| **Els errors** | Sense `set -euo pipefail` o equivalent: si una ordre falla, continua com si res |
| **Les variables** | Sense cometes: un espai trenca l'ordre |

## Els paquets fantasma

Els models recomanen paquets que no existeixen, i sovint **repeteixen el mateix nom inventat**. Algú pot registrar aquell
nom i esperar. Abans d'instal·lar res:

1. Existeix? Des de quan? Qui el manté? Té repositori i activitat?
2. És el nom exacte de la documentació oficial, o només s'hi assembla?
3. Millor el paquet de la distribució (`apt`, `dnf`) que un de PyPI o npm.

```bash
python3 exemples/lab3-paquet/verifica-paquets.py requests empresalab-parser-registres
```

```text
requests: existeix des del 2011-02-14 (163 versions, l'última del 2026-05-14).
empresalab-parser-registres: NO EXISTEIX. Algú podria registrar aquest nom demà amb codi maliciós.
```

La sortida és del 24/12/2026. Que un paquet existeixi **no** vol dir que sigui de confiança.

## Eines que no s'inventen res

| Llenguatge | Eina | Què troba |
| --- | --- | --- |
| Bash | `shellcheck guio.sh` | Cometes que falten, errors de sintaxi, trampes conegudes |
| PowerShell | `Invoke-ScriptAnalyzer guio.ps1` | Males pràctiques i algunes d'insegures |
| Python | `python3 -m py_compile` i `ruff check` | Sintaxi i errors freqüents |
| Qualsevol | Una prova amb dades de mentida | Si fa el que diu |

!!! warning "Una anàlisi neta no vol dir segur"
    Al guió del [laboratori 3](labs/lab3-paquet.md), ShellCheck només avisa de les cometes. No diu res del paquet
    fantasma, de la clau escrita ni de `curl -k`. Això ho ha de veure una persona.

## Prova-ho

Escriu tu un guió que compti els fitxers `.log` d'una carpeta i digui quant ocupen. Després demana a la IA que **el
revisi**, no que l'escrigui. Accepta només els canvis que sàpigues explicar, i passa ShellCheck abans i després.

!!! danger "🔒 Seguretat: claus i llicències"
    - No enganxis al xat un codi amb claus. Si ja ho has fet, canvia-les ([L1](l01-dades.md)).
    - El codi generat pot semblar-se molt a codi amb llicència. Per a un lliurament, declara'n l'origen.
    - Als repositoris, activa el *secret scanning*.

## Comprova què has après

??? question "El codi funciona a la primera. Per què encara l'has de revisar?"
    Perquè has provat el cas bo. Falta el cas amb espais al nom, sense permisos, amb el disc ple o amb una entrada hostil.

??? question "Un paquet té el nom que buscaves però es va publicar fa tres dies. Què fas?"
    No l'instal·les. Busca el nom a la documentació oficial i espera o tria'n un de conegut.
