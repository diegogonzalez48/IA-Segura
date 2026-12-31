# Traduir, llegir documents, càmeres i NPU

<p class="revisio" data-revisio="2026-12-31" data-dies="90">Última revisió: <strong>31/12/2026</strong>. Aquest contingut caduca: comproveu-lo a la font oficial. <a href="https://github.com/diegogonzalez48/IA-Segura/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    Quatre temes que surten sovint a la feina i que no tenien lloc a les altres comparatives. **No n'hem provat cap eina.**

## Traduir al català i des del català

| Eina | Qui la fa | On s'executa | Compte amb |
| --- | --- | --- | --- |
| [Traductor de Softcatalà](https://www.softcatala.org/traductor/) | Softcatalà, sense ànim de lucre (Catalunya) | Web, i de codi obert | Mireu al web què fa amb els textos. En qualsevol cas, res de vermell |
| [SalamandraTA 7B](https://huggingface.co/BSC-LT/salamandraTA-7b-instruct) | BSC (Barcelona, públic) | **Local**, amb [GGUF oficial](https://huggingface.co/BSC-LT/salamandraTA-7B-instruct-GGUF) | Fet per traduir: 35 llengües europees. Mireu la llicència a la fitxa |
| TranslateGemma 12B | Google (Estats Units) | **Local** | Alternativa general, amb català |

Un xat general també tradueix, però de vegades resumeix o «millora». Comproveu sempre **ordres, números, noms i negacions**: el
mateix que al [lab 6](labs/lab6-veu.md).

## Llegir documents escanejats

| Model | Qui el fa | On s'executa | Compte amb |
| --- | --- | --- | --- |
| [Granite Docling V2](https://huggingface.co/ibm-granite/granite-docling-v2-500m) (novembre de 2026) | IBM (Estats Units) | **Local**, molt petit | Apache 2.0. 13 llengües: comproveu el català |
| [PaddleOCR-VL-1.8](https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8) (desembre de 2026) | Baidu (**Xina**) | **Local**, molt petit | Apache 2.0. Surt a dalt de tot en [OmniDocBench](https://github.com/opendatalab/OmniDocBench) |
| [Mistral OCR 4.1](https://docs.mistral.ai/models/ocr-4-1) | Mistral AI (**França**) | Núvol, 4 US$ per 1.000 pàgines | [Té català](https://docs.mistral.ai/resources/languages) |
| Tesseract | Projecte de codi obert | **Local**, sense gràfica | No és IA generativa: per a text imprès net, sovint n'hi ha prou |

Una factura o un DNI escanejats són **vermells** al [semàfor](semafor.md). I un document pot portar text amagat amb ordres per a la IA:
[lab 5](labs/lab5-document.md).

## Càmeres que reconeixen coses

| Peça | Qui la fa | Per a què | Compte amb |
| --- | --- | --- | --- |
| [Frigate](https://github.com/blakeblackshear/frigate) | Frigate, Inc., codi obert (MIT) | Gravador que detecta persones i objectes, **tot en local** | Versió **0.18.4** o posterior: abans, una [fallada](https://github.com/blakeblackshear/frigate/security/advisories/GHSA-7822-v38f-8p44) deixava entrar com a administrador sense contrasenya |
| [RF-DETR](https://github.com/roboflow/rf-detr) | Roboflow (Estats Units) | Detectar objectes en un programa propi | Apache 2.0 de Nano a Large; XL i 2XL, no |
| [Ultralytics YOLO](https://www.ultralytics.com/license) | Ultralytics | El mateix, i el més conegut | **AGPL**: si en feu un producte tancat, cal pagar llicència |

!!! danger "🔒 No a l'aula"
    L'AEPD [no considera adequat](https://www.aepd.es/guias/guia-proteccion-datos-ambito-educativo.pdf) posar càmeres a classe per vigilar la convivència. Practiqueu amb **objectes** o amb vídeos sense
    persones. Frigate també sap reconèixer cares: aquesta funció, apagada.

## Un PC amb NPU, em cal?

La **NPU** és un xip per a feines d'IA petites i constants, amb poc consum: subtítols, desenfocar el fons, millorar l'àudio.

- **Per als laboratoris, no.** A la [llista de maquinari d'Ollama](https://docs.ollama.com/gpu) només hi ha gràfiques, cap NPU.
- Els «TOPS» de la publicitat **no diuen** si un xat anirà de pressa. Compten més la RAM i la gràfica: [quanta memòria cal](maquinari.md#quanta-memoria-cal-de-debo).
- Sí que serveix amb programes fets per a ella, com Foundry Local (Microsoft) o Lemonade (AMD), i amb models petits.
- Si un portàtil en porta, perfecte. Pagar més només per això, no.

## Comprova què has après

??? question "Per què un traductor petit pot ser millor que un xat gran?"
    Perquè només tradueix: no resumeix ni respon. I en local, el document no surt de l'equip.

??? question "Un portàtil anuncia 80 TOPS. Anirà bé amb Ollama?"
    No se sap: la NPU no surt al maquinari compatible d'Ollama. Mireu quanta RAM i quina gràfica té.
