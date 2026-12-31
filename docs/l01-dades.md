# L1 · Dades i confiança

<p class="revisio" data-revisio="2026-12-24" data-dies="90">Última revisió: <strong>24/12/2026</strong>. Aquest contingut caduca: comproveu-lo a la font oficial. <a href="https://github.com/diegogonzalez48/IA-Segura/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    Quan escrius en un xat al núvol, **envies un fitxer a una altra empresa**. Abans de fer-ho cal saber tres coses:
    què hi envies, amb quin compte i què en pot fer el proveïdor.

<figure markdown="span">
  [![En local, la pregunta no surt de l'equip; al núvol, arriba a una altra empresa](assets/images/cami-dades.svg){ width="800" loading=lazy }](assets/images/cami-dades.svg)
  <figcaption>Les tres preguntes de la capsa taronja es responen llegint les condicions del compte.</figcaption>
</figure>

## Primer, el semàfor

Verd, groc o vermell: les definicions són al [semàfor de dades](semafor.md). Classifica aquestes dades i compara-ho amb
la solució:

| Dada | Color? |
| --- | --- |
| 1. La sortida de `man sshd_config` | |
| 2. El `show running-config` d'un commutador del laboratori, amb contrasenyes | |
| 3. El mateix fitxer sense contrasenyes ni adreces públiques | |
| 4. Una captura del correu del centre amb noms de companys | |
| 5. Un guió teu que llegeix la clau d'un fitxer a part | |
| 6. L'esquema de xarxa de l'empresa on fas l'estada | |

??? success "Solució"
    1 verd · 2 **vermell** · 3 groc · 4 **vermell** · 5 verd · 6 **vermell**, encara que hi canviïs els noms: la
    topologia pot identificar l'empresa. Demana per escrit quines normes hi tenen.

## Les cinc preguntes a qualsevol eina

Abans de res, comprova que ets **al web de debò**: [empreses i dominis oficials](fabricants.md).

| Pregunta | On es mira |
| --- | --- |
| Fa servir els xats per **entrenar**? | Ajustos de privadesa del compte |
| Quant de temps els **guarda**, i si s'esborren de debò? | Política de privadesa |
| Té **memòria** entre xats? | Ajustos de memòria o personalització |
| On són els servidors i **qui més** hi té accés? | Contracte o llista de subencarregats |
| És un compte **personal o del centre**? | Domini amb què has entrat |

El tipus de compte canvia les condicions: el d'empresa o d'educació sol tenir un contracte que el personal no té. Les
diferències són a la [comparativa](nuvol.md).

## Prova-ho: la fitxa de l'eina

Per parelles, trieu una eina de la comparativa. **Sense crear cap compte**, ompliu la
[fitxa d'ajustos](plantilles.md#fitxa-dajustos-duna-eina) només amb la documentació oficial. Poseu l'enllaç i la data a
cada resposta. Si una resposta no surt enlloc, escriviu «no ho diu»: també és un resultat.

!!! danger "🔒 Seguretat: els errors que no es poden desfer"
    - **Has enganxat una contrasenya o una clau.** Esborrar el xat no n'hi ha prou: canvia la clau ara mateix.
    - **Has compartit un xat amb un enllaç.** Qualsevol que el tingui el pot llegir, i alguns han arribat als cercadors.
      Revisa i anul·la els enllaços compartits.
    - **Has enganxat dades d'altres persones.** Avisa el docent o el responsable: pot ser una violació de seguretat que
      s'ha de gestionar amb terminis.

## Errors típics

| Creença | Realitat |
| --- | --- |
| «És de pagament, per tant és privat» | Depèn del tipus de compte i dels ajustos, no del preu |
| «He tret els noms» | Un horari, una IP pública o una topologia també identifiquen |
| «He esborrat el xat» | Pot quedar un temps als sistemes del proveïdor |
| «És local, no he de pensar en res» | El responsable de protegir-ho ets tu |

## Comprova què has après

??? question "Per què un compte del centre no és el mateix que el teu compte personal a la mateixa eina?"
    Perquè el centre actua amb un contracte i uns ajustos propis. Amb el personal acceptes tu les condicions generals.

??? question "Has desactivat l'entrenament. Ja pots enganxar-hi dades vermelles?"
    No. Les dades continuen sortint de l'equip i guardant-se en un tercer. L'entrenament només és un dels usos.
