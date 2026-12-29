# L3 · Demanar bé i verificar

<p class="revisio" data-revisio="2026-12-29" data-dies="180">Última revisió: <strong>29/12/2026</strong>. Aquest contingut caduca: comproveu-lo a la font oficial. <a href="https://github.com/diegogonzalez48/IA-Segura/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    Una bona pregunta dona **context, versió i format**, i demana com es pot comprovar la resposta. Però la feina important
    ve després: cap resposta val fins que no l'has contrastada amb una font que no sigui la IA.

## Una pregunta que es pot comprovar

=== "Fluixa"

    > Com configuro el tallafoc?

=== "Bona"

    > Tinc un Ubuntu 26.04 amb Nginx als ports 80 i 443 i SSH al 22. Vull que SSH només sigui accessible des de
    > 192.168.150.0/24. Fes servir `ufw`. Dona'm les ordres en l'ordre correcte perquè no em quedi fora, explica cada
    > una en una línia i digues-me com comprovo cada pas. Si no n'estàs segur d'alguna cosa, digues-ho.

| Peça | A l'exemple |
| --- | --- |
| **Situació i versió** | Ubuntu 26.04, Nginx, SSH |
| **Objectiu** | SSH només des d'una xarxa |
| **Límits** | Amb `ufw` i sense quedar fora |
| **Format** | Ordres, una línia d'explicació |
| **Comprovació** | Com es verifica cada pas |
| **Permís per dubtar** | «Si no n'estàs segur, digues-ho» |

Demanar que dubti ajuda, però **no garanteix** que ho faci.

## Una conversa per a cada tasca

El model torna a llegir **tota la conversa** a cada pregunta. Si és llarga o barreja temes, es distreu, repeteix errors vells i
va més lent.

| Situació | Què fer |
| --- | --- |
| Canvies de tema | **Xat nou** |
| L'has corregit dues vegades i continua malament | **Xat nou**, amb una pregunta que ja inclogui el que has après |
| La conversa és llarga però encara la necessites | Demana un resum de decisions i dades, **revisa'l** i enganxa'l en un xat nou |

Començar un xat nou **no esborra** l'anterior ni les dades que ja hi has enviat: vegeu la [L1](l01-dades.md).

## La verificació en quatre passos

1. **Llegeix-ho i explica-ho.** Si no saps què fa una opció, no l'executis.
2. **Busca-ho a la font de la teva versió:** `man`, `--help` o la documentació oficial. No serveix preguntar-ho a la
   mateixa IA: «n'estàs segur?» només li demana un altre text.
3. **Prova-ho** en una màquina virtual amb instantània.
4. **Comprova l'efecte**, no el missatge: després de tocar el tallafoc, prova de connectar-t'hi des d'una altra màquina.

```bash
man ufw                      # existeix aquesta opció, en aquesta versió?
ufw --dry-run enable         # què faria, sense fer-ho
sudo ufw status numbered     # què ha quedat de debò
```

## Prova-ho: caça la mentida

El docent reparteix aquestes afirmacions com si les hagués dit una IA. **Quines són falses?** Cal citar la font.

1. `ss -tlnp` mostra els ports TCP en escolta i el procés, si tens permisos.
2. `chmod 640` permet que el grup modifiqui el fitxer.
3. `systemctl enable` engega el servei immediatament.
4. A una xarxa `/26` hi caben 62 equips.
5. `grep -c` compta les línies que coincideixen, no les coincidències.
6. `rsync --delete` esborra a l'origen els fitxers que ja ha copiat.

??? success "Solució"
    Falses: **2** (el grup només llegeix), **3** (només el prepara per a l'arrencada; ho fa tot `enable --now`) i **6**
    (esborra **al destí** el que ja no és a l'origen; el que descriu és `--remove-source-files`). Totes tres sonen bé.

!!! danger "🔒 Seguretat: del xat a la terminal"
    - No enganxis mai directament a una terminal de root. Passa per un editor i llegeix-ho sencer.
    - Desconfia de tot el que baixa i executa de cop (`curl … | sudo bash`), encara que sigui la instal·lació oficial.
    - Si l'ordre esborra, formata, obre un port o canvia permisos, atura't i torna al pas 1.

## Registra-ho

Cada ús que acabi en un lliurament es declara amb la [plantilla de declaració](plantilles.md#declaracio-dus-dia): eina,
finalitat, què has preguntat, què has canviat i **com ho has verificat**.

## Comprova què has après

??? question "La IA et dona l'enllaç a la documentació oficial. Ja està verificat?"
    No. L'enllaç pot no existir o no dir això. Cal obrir-lo i trobar-hi la frase.

??? question "Portes vint missatges i la IA insisteix en una opció que ja has vist que no existeix. Què fas?"
    Un xat nou. A l'actual, l'error hi surt escrit moltes vegades i el model el torna a llegir a cada resposta.

??? question "Per què preguntar «segur?» no és una verificació?"
    Perquè qui respon és el mateix model. Sovint canvia de resposta només perquè has dubtat, tant si era correcta com si no.
