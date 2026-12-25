# L2 · Comparar amb mètode

<p class="revisio" data-revisio="2026-12-24" data-dies="180">Última revisió: <strong>24/12/2026</strong>. Aquest contingut caduca: comproveu-lo a la font oficial. <a href="https://github.com/diegogonzalez48/IA-Segura/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    «Aquesta IA és la millor» no vol dir res si no diu **per a què, mesurat com i quin dia**. Per triar una eina calen
    les mateixes tasques, uns criteris escrits abans de mirar les respostes i algú que puntuï sense saber de qui són.

## Per què els rànquings no basten

- Mesuren tasques que potser no són les teves, i gairebé mai en català.
- El model pot haver vist les preguntes durant l'entrenament.
- Canvien cada setmana, i el nom del producte es manté encara que canviï el model de sota.
- De vegades els publica qui ven l'eina.

Quins són fiables i on es consulten: [Rànquings i campionats](classificacions.md).

## Les cinc regles d'una comparació justa

1. **Les mateixes preguntes**, escrites igual, en un xat nou cada vegada.
2. **Solució i criteris abans** de veure cap resposta.
3. **A cegues:** qui puntua no sap quina eina ha respost.
4. **Preguntes trampa**, per veure si l'eina diu «això no existeix».
5. **Data, versió i ajustos** apuntats. Sense això, ningú no ho pot repetir.

## No tot és la qualitat

| Criteri | Pregunta |
| --- | --- |
| **Dades** | Hi puc posar el que necessito? Si és que no, l'eina queda **descartada** per bona que sigui |
| **Correcció** | Encerta les meves tasques? |
| **Honestedat** | Diu «no ho sé» quan toca? |
| **Temps** | Quant triga en el meu equip? |
| **Cost** | Quant val per a tot el grup i tot el curs? Què passa si pugen el preu? |
| **Sortida** | Puc canviar d'eina sense perdre la feina? |

!!! tip "L'ordre importa"
    Primer els requisits que descarten (dades, autorització, llicència) i després la puntuació. Una nota alta no
    compensa un requisit que no es compleix.

## Prova-ho: calcula el cost total

`empresa.lab` té 12 persones i vol un assistent. Compara dues opcions a un any vista:

- **Núvol:** 12 llicències a 20 € al mes.
- **Local:** un equip de 1.500 €, 15 W de mitjana addicional tot l'any a 0,20 €/kWh, i 2 hores al mes de manteniment a 30 €.

??? success "Solució"
    - Núvol: 12 × 20 × 12 = **2.880 €** l'any.
    - Local, el primer any: 1.500 + 0,015 × 8.760 × 0,20 (≈ 26) + 2 × 12 × 30 (720) = **≈ 2.246 €**. El segon, uns 746 €.

    Les xifres són inventades. La conclusió no és «local és més barat»: falta comptar la qualitat, què passa si l'equip
    s'espatlla i qui respon de la seguretat. El **manteniment** és la partida que tothom oblida.

!!! danger "🔒 Seguretat: comparar no és una excusa per pujar dades"
    Les proves es fan amb dades verdes. I cap alumne no està obligat a crear un compte personal: si no hi ha cap eina
    autoritzada, es comparen models locals.

Ara ja pots fer el [laboratori 1](labs/lab1-comparativa.md).

## Comprova què has après

??? question "Per què convé escriure la solució abans de llegir les respostes?"
    Perquè una resposta ben escrita et convenç, i acabes adaptant el criteri a la resposta que t'ha agradat.

??? question "Una eina treu 19/20 i una altra 17/20 amb deu preguntes. Quina és millor?"
    Amb deu preguntes, dos punts poden ser casualitat. Mirant quines han fallat sabràs més que mirant el total.
