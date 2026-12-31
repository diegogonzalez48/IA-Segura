# Realitat augmentada i IA: ulleres, visors i mòbils

<p class="revisio" data-revisio="2026-12-31" data-dies="90">Última revisió: <strong>31/12/2026</strong>. Aquest contingut caduca: comproveu-lo a la font oficial. <a href="https://github.com/diegogonzalez48/IA-Segura/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    La realitat augmentada posa informació **a sobre del que veus**. La IA hi fa d'ulls: reconeix què hi ha al davant. Per
    això necessita una càmera engegada, i aquí hi ha el problema: **qui hi surt no ha dit que sí**. Per començar n'hi ha
    prou amb un mòbil.

!!! warning "No n'hem provat cap"
    Dades del desembre de 2026. Molts aparells nous **encara no es venen a Espanya**: comproveu-ho abans de fer cap pressupost.

## Tres coses que es confonen

| Nom | Què veus | Aparell típic |
| --- | --- | --- |
| **Augmentada** (AR) | El món real, amb dades a sobre | Mòbil, o ulleres amb pantalla transparent |
| **Mista** (MR) | El món real a través d'unes càmeres, amb objectes que semblen ser-hi | Visor, com Meta Quest 3 |
| **Virtual** (VR) | Res del món real | El mateix visor, tancat |

Moltes «ulleres amb IA» **no són realitat augmentada**: porten càmera, micròfon i altaveu, però cap pantalla.

## Què hi fa la IA

| La IA… | Exemple a `empresa.lab` | Es pot fer sense IA? |
| --- | --- | --- |
| Reconeix un objecte | Apuntes a un commutador i et diu el model | **Sí:** un codi QR enganxat és més fiable |
| Llegeix text | Tradueix un avís o copia un número de sèrie | No, però es pot fer amb una foto |
| Escolta i respon | «Quin és el pas següent?», amb les mans ocupades | A mitges: una llista en pantalla |
| Crea objectes 3D | Una maqueta del CPD per passejar-hi ([D'imatge a 3D](imatge-3d.md)) | Sí: dissenyant-los |

!!! tip "Comença pel QR"
    Un QR a cada armari, que obre la fitxa de l'equip a la intranet, dona gairebé tot el valor. No filma ningú, no
    s'equivoca de model i costa un full de paper.

## Aparells

| Aparell | Qui el fa | Actualitzacions de seguretat fins al | Es ven a Espanya? | Compte amb |
| --- | --- | --- | --- | --- |
| **El mòbil o la tauleta que ja tens** | Google o Apple | Depèn del model | Sí | El millor punt de partida |
| **[Meta Quest 3S i 3](https://www.meta.com/es-es/help/policies/1268845083754899/)** | Meta (Estats Units) | **3S: 15/10/2029. 3: 10/10/2028**, com a mínim | Sí | Demana un compte de Meta. Des del febrer de 2026, Meta [ja no ven la versió per a empreses](https://www.meta.com/blog/an-update-on-meta-for-work/) ni la gestió centralitzada |
| **[Samsung Galaxy XR](https://news.samsung.com/uk/galaxy-xr-is-available-to-buy-now-in-the-uk)** | Samsung (Corea del Sud), amb Android XR | Samsung promet suport, però no n'hem trobat la data | No ho hem pogut confirmar. Al Regne Unit, des del juliol de 2026 | Admet Android Enterprise, la gestió d'aparells per a empreses |
| **[XREAL Aura](https://blog.google/products-and-platforms/platforms/android/xreal-aura/)** | XREAL (**Xina**), amb Android XR | No ho hem trobat | No: només als Estats Units, el Canadà, el Japó i Corea | Ulleres transparents, amb cable a un mòdul |
| **HoloLens 2** | Microsoft (Estats Units) | [31/12/2027](https://learn.microsoft.com/en-us/hololens/hololens-release-notes) | Ja no es fabrica | Només si ja en teniu. **No en compreu de segona mà** |

**Si se n'ha de comprar un:** Quest 3S, perquè és el que té una data de suport publicada més llunyana. Per a un grup, abans de res
aclariu amb quin compte s'entra i qui en respon.

No espereu un producte anunciat per fer un projecte.

## Programes

| Programa | Qui el fa | Per a què |
| --- | --- | --- |
| **WebXR** | Estàndard web | AR dins del navegador, sense instal·lar res. Va bé a Android; a l'iPhone, comproveu-ho |
| **[OpenXR 1.1](https://www.khronos.org/openxr/)** | Khronos, consorci | El que cal demanar: el mateix programa serveix per a visors de marques diferents |
| **[Godot](https://godotengine.org/article/godot-xr-update-mar-2026/)** | Fundació Godot, codi obert | Fer-ne un de propi, gratis i sense compte |
| **Unity** 6.7 LTS | Unity (Estats Units) | El més estès a la feina. Cal compte: mireu la llicència |

**Consell d'administrador:** compreu per l'estàndard (OpenXR), no per la marca. Els visors duren pocs anys, i HoloLens n'és l'exemple.

## 🔒 Ulleres amb càmera: la norma, avui

<figure markdown="span">
  [![Qui porta les ulleres accepta les condicions, però la càmera grava també qui passa pel davant; les imatges van al mòbil i al núvol del fabricant](assets/images/ulleres-camera.svg){ width="800" loading=lazy }](assets/images/ulleres-camera.svg)
  <figcaption>El consentiment de qui les porta no val per als altres.</figcaption>
</figure>

L'[AEPD](https://www.aepd.es/prensa-y-comunicacion/notas-de-prensa/aepd-informa-sobre-las-gafas-inteligentes-con-camara-resoluciones) ho va explicar el **29/12/2026**. També ho
recull [Confilegal](https://confilegal.com/20261230-las-gafas-inteligentes-a-examen-legal-de-la-prohibicion-en-zaragoza-a-las-advertencias-de-la-aepd/):

- El teu permís val per a **les teves dades**, no per a les de la gent que graves.
- Que hi hagi un llum encès **no és** tenir permís. Cal avisar abans.
- Una empresa o un organisme que en faci servir necessita base legal, informar i recollir el mínim.
- No es graven converses d'altri, ni vestidors, lavabos o piscines.

El comitè europeu de protecció de dades posa les [escoles i els llocs amb menors](https://www.edpb.europa.eu/documents/statement/statement-of-the-edpb-on-smart-glasses_es) entre els contextos
especialment sensibles. Als Països Baixos, un jutge va [prohibir la venda](https://confilegal.com/20261230-las-gafas-inteligentes-a-examen-legal-de-la-prohibicion-en-zaragoza-a-las-advertencias-de-la-aepd/) d'alguns models de Meta el 24/12/2026: és provisional i no
s'aplica a Espanya.

!!! danger "A classe i a l'empresa de l'estada"
    - **Ulleres amb càmera o micròfon, no.** Ni en proves ni en exàmens, ni «apagades». És el criteri d'aquest curs: pregunteu quin té el centre.
    - Al CPD, encara menys: una passejada grava etiquetes, pantalles, IP i contrasenyes enganxades.
    - Reconèixer cares o emocions de l'alumnat, mai: [usos prohibits](usos.md).
    - N'hi ha sense càmera, però amb **micròfons** que envien l'àudio al fabricant. Sense càmera no vol dir sense risc.
    - Si algú les necessita per una discapacitat, és un altre cas: es parla amb el centre i es busca la manera.

## Un visor és un ordinador més

- [ ] Compte del centre, no el personal d'un alumne ni d'un docent.
- [ ] Xarxa a part i **zona lliure de persones** mentre les càmeres són enceses.
- [ ] Actualitzat **abans** de la sessió: un visor apagat en un armari no s'actualitza.
- [ ] Cap aplicació fora de la botiga oficial, tret de les que feu vosaltres.
- [ ] Esborrar el mapa de l'habitació, les captures i el compte en acabar: el visor recorda la sala.
- [ ] Data de fi de suport a l'inventari, com amb qualsevol equip.
- [ ] Espai lliure, algú que vigili i parar si algú es mareja. Netejar-lo entre persones. Mireu l'edat mínima.

## Prova-ho (45 minuts, amb un mòbil o sense)

Etiqueta el bastidor del laboratori, amb dades inventades.

1. Escriviu la fitxa de tres equips: nom, funció i a qui avisar. **Què no hi posareu**, si qualsevol la pot llegir?
2. Feu un QR per a cada fitxa, amb un programa local: `sudo apt install qrencode` i `qrencode -o sw01.png "https://intranet.empresa.lab/sw01"`.
3. Compareu-ho amb demanar a una IA local que reconegui l'equip en una foto. Quina encerta més? Quina triga més?
4. Decidiu: per a `empresa.lab`, val la pena un visor?

## Comprova què has après

??? question "Portes unes ulleres amb el llum de gravar encès. Ja pots gravar els companys?"
    No. Veure un llum no és donar permís. Cal avisar abans, i a un centre amb menors, senzillament, no es fa.

??? question "Et regalen un HoloLens 2. El poses a la xarxa de l'empresa?"
    Fins al 31/12/2027 té pedaços; després, no. Si el fas servir, aïllat i amb la data de retirada decidida des del primer dia.

??? question "Quan és millor un QR que la IA?"
    Quan necessites saber exactament quin equip és. La IA diu «sembla un commutador»; el QR diu quin.
