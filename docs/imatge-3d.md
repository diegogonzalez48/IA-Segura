# D'imatge a 3D i impressió: comparativa

<p class="revisio" data-revisio="2026-12-31" data-dies="90">Última revisió: <strong>31/12/2026</strong>. Aquest contingut caduca: comproveu-lo a la font oficial. <a href="https://github.com/diegogonzalez48/IA-Segura/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    La IA pot fer un model 3D a partir d'una foto. Va bé per a **figures i maquetes**. Per a una **peça que ha d'encaixar**, no:
    s'inventa la part que la foto no ensenya i no sap les mides. I un fitxer 3D d'internet **pot portar ordres** per al teu
    ordinador.

!!! warning "No n'hem provat cap"
    Les eines s'han triat amb els mateixos quatre criteris que la [comparativa multimèdia](multimedia.md#com-les-hem-triat). Sortir
    aquí no vol dir estar autoritzada pel centre. Dades del desembre de 2026.

<figure markdown="span">
  [![De la imatge al model, la revisió, el laminador i la impressora, amb els avisos de cada pas](assets/images/imatge-a-peca.svg){ width="800" loading=lazy }](assets/images/imatge-a-peca.svg)
  <figcaption>La IA només fa el segon pas. La resta depèn de tu.</figcaption>
</figure>

## Primer, tria el camí

| Vull fer… | Camí | Per què |
| --- | --- | --- |
| Una figura, una mascota pròpia, una maqueta | Imatge a 3D amb IA | La forma importa més que la mida |
| Un suport per a un commutador, una guia de cables, una tapa | **CAD**, mesurant amb un peu de rei | Ha d'encaixar, i s'ha de poder corregir |
| Una peça senzilla amb mides variables | OpenSCAD: el model és **codi** | Un xat pot fer l'esborrany i tu el pots llegir, com a la [L7](l07-codi.md) |
| Una peça que algú ja ha fet | Un catàleg, mirant la llicència | No cal IA |

## Models d'imatge a 3D

| Model | Qui el fa | On s'executa | Llicència o preu | Compte amb |
| --- | --- | --- | --- | --- |
| [TRELLIS.2](https://github.com/microsoft/TRELLIS.2) (desembre de 2025) | Microsoft (Estats Units) | **Local**, provat pel fabricant només a Linux | Gratuït, MIT. Algunes peces que fa servir tenen llicència pròpia | El fabricant demana una NVIDIA de **24 GB**. Cal convertir el resultat a STL |
| [SAM 3D Objects](https://github.com/facebookresearch/sam-3d-objects) (novembre de 2025) | Meta (Estats Units) | **Local**, Linux | Llicència pròpia de Meta: llegiu-la | Demana [**32 GB**](https://github.com/facebookresearch/sam-3d-objects/blob/main/doc/setup.md). Reconstrueix un objecte dins d'una foto; la versió per a cossos de persones, no la feu servir |
| [Stable Point Aware 3D](https://huggingface.co/stabilityai/stable-point-aware-3d) (gener de 2025) | Stability AI (**Regne Unit**) | **Local** | Gratuït fins a 1 milió de dòlars d'ingressos l'any | Uns 10,5 GB de memòria gràfica, i menys en mode reduït. És el més antic i dona menys detall, però és el que menys demana |
| [Meshy 7.5](https://docs.meshy.ai/en/api/changelog) (novembre de 2026) | Meshy LLC (Estats Units) | Núvol | Gratuït: 100 crèdits i 10 baixades al mes. [De pagament](https://www.meshy.ai/pricing), des de 20 US$ al mes, o 12 si es paga tot l'any | Exporta STL i 3MF. Al pla gratuït [només es baixa el model senzill](https://help.meshy.ai/en/articles/15696428-what-is-included-on-the-free-plan), Meshy 6 Lite, amb llicència CC BY 4.0: **has de citar Meshy**. ⚠ Pot entrenar amb el que hi puges, i l'edat mínima és de 14 anys: [vegeu la taula](multimedia.md#que-fan-amb-el-que-hi-puges) |

TRELLIS.2 té un any. No n'hem trobat cap de més nou amb llicència lliure i fabricant conegut.

En un PC d'aula sense gràfica no en funciona cap de les locals.

### Per què no hi surten

| Eina | Motiu |
| --- | --- |
| **Hunyuan3D** 2.0 i 2.1 (Tencent), en local | La [llicència](https://huggingface.co/tencent/Hunyuan3D-2/blob/main/LICENSE) **no s'aplica a la Unió Europea**. Surt a molts tutorials com a «gratuït i obert» |
| **Tripo** | El web de preus i les condicions [no diuen el mateix](https://www.tripo3d.ai/topics/tripo-vs-meshy-full-comparison-2027) sobre l'ús comercial del pla gratuït |
| **Rodin** (Hyper3D) | Coneguda i ben valorada, però no n'hem comprovat l'empresa ni les condicions |
| **MakerLab** (Bambu Lab) | No és un model: hi tries motors d'altres empreses. Cal mirar quin rep la foto i amb quines condicions |

## Programes per dissenyar i laminar

Fusion, Blender i Prusa ja es poden controlar des d'una IA: [què permeten i quins riscos tenen](maquinari.md#maquines-que-es-controlen-des-de-la-ia).

| Programa | Qui el fa | Per a què |
| --- | --- | --- |
| [Tinkercad](https://www.tinkercad.com/) | Autodesk (Estats Units) | Començar, al navegador. Cal compte: mireu les condicions per a centres |
| [FreeCAD](https://www.freecad.org/) | Projecte FreeCAD, codi obert | Peces mecàniques amb mides |
| [OpenSCAD](https://openscad.org/) | Projecte OpenSCAD, codi obert | Peces escrites com a codi: van a Git i es comparen |
| [Blender](https://www.blender.org/) | Blender Foundation (**Països Baixos**) | Reparar malles i convertir GLB a STL |
| [PrusaSlicer](https://github.com/prusa3d/PrusaSlicer) | Prusa Research (**Txèquia**) | Laminador: converteix el model en ordres per a la impressora |
| [OrcaSlicer](https://github.com/OrcaSlicer/OrcaSlicer) | Comunitat, codi obert | Laminador per a moltes marques |

Quina impressora, amb quina API i fins quan té suport: [Maquinari](maquinari.md).

## 🔒 Un 3MF no és només una peça

Un **STL** només té triangles. Un **3MF** és un ZIP amb la peça, la configuració del laminador i, de vegades, **ordres**.

| Fallada | Què passava | Solució |
| --- | --- | --- |
| [CVE-2023-47268](https://github.com/prusa3d/PrusaSlicer/issues/15886), PrusaSlicer fins a la 2.6.1. Publicada el maig de 2026 | Un projecte 3MF podia executar ordres al teu equip en exportar el G-code | Versió nova, i no obrir projectes de desconeguts |
| [Rutes de fitxers](https://github.com/prusa3d/PrusaSlicer/releases/tag/version_2.9.8), PrusaSlicer | Diverses fallades amb les rutes que hi ha dins d'un 3MF, una configuració o un G-code | **2.9.8**, del 10/12/2026 |
| [Escriptura fora de la carpeta](https://github.com/OrcaSlicer/OrcaSlicer/pull/12860), OrcaSlicer | Un 3MF podia escriure fitxers a qualsevol lloc del disc | **2.3.2** o posterior |

Mira el fitxer **sense obrir-lo**:

```bash
cd exemples/model-3d
python3 mira_model.py ~/Baixades/projecte.3mf
```

```text
5 fitxers a dins
AVÍS  ruta que surt de la carpeta: '../../.bashrc'
AVÍS  ordre de postprocessament a 'Metadata/Slic3r_PE.config': '/tmp/fes-alguna-cosa.sh'
No l'obriu fins a aclarir-ho.
```

El guió busca aquests dos senyals i prou: que no digui res **no vol dir que sigui segur**. Si només vols la peça, baixa l'STL.

!!! danger "🔒 El que no s'imprimeix ni es puja"
    - **Cares o cossos de persones reals**, tampoc els d'un company «de broma». Una foto és vermella al [semàfor](semafor.md).
    - **Claus, armes o peces d'armes.** Una foto d'una clau permet copiar-la: que no surti a cap imatge.
    - Personatges, logotips i dissenys d'altri. Que ho hagi fet una IA no te'n dona els drets.
    - Peces de les quals depengui la seguretat d'algú, o que toquin menjar o corrent elèctric.
    - La impressora no es deixa sola ni s'obre a Internet: va a la xarxa aïllada, com qualsevol equip amb un servidor web.

## Abans d'imprimir

- [ ] **Mida.** L'STL no diu la unitat. Comprova-la: una figura de 2 mm o de 2 m és un error habitual.
- [ ] **Malla tancada.** Si té forats, el laminador la pot interpretar malament. `mira_model.py` compta les arestes obertes.
- [ ] **El darrere.** La IA se l'ha inventat: gira el model i mira'l sencer.
- [ ] **Parets i suports**, a la vista prèvia capa per capa.
- [ ] **Llicència** del model i de la imatge original. Mireu les normes del catàleg: alguns obliguen a marcar els models fets amb IA.
- [ ] Temps i grams de plàstic. Val la pena, o en fas una prova petita?

## Prova-ho (30 minuts, sense impressora)

Necessiteu un suport per a una caixa de 60 × 40 mm, de `empresa.lab`.

1. Demaneu a la IA local un esborrany en **OpenSCAD**, amb les mides com a variables al principi.
2. Llegiu el codi. Quina mida ha suposat sense dir-ho?
3. Exporteu l'STL i passeu-hi `mira_model.py`. Les mides són les que volíeu?
4. Deixeu 0,3 mm de marge a cada costat i torneu-ho a exportar. Amb una malla feta des d'una foto, ho hauríeu pogut fer?

## Comprova què has après

??? question "Tens una foto d'una peça trencada. La IA te'n fa el model. Encaixarà?"
    Segurament no. La foto no té mides i la IA inventa el que no es veu. Es mesura i es dibuixa amb CAD.

??? question "Baixes un 3MF d'un fòrum. Per què és millor l'STL?"
    Perquè l'STL només porta la forma. El 3MF també pot portar configuració i ordres, i hi ha hagut fallades que se n'aprofitaven.
