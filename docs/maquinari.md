# Maquinari per a la IA: impressores, robots i equips

<p class="revisio" data-revisio="2026-12-31" data-dies="90">Última revisió: <strong>31/12/2026</strong>. Aquest contingut caduca: comproveu-lo a la font oficial. <a href="https://github.com/diegogonzalez48/IA-Segura/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    Una impressora o un robot és un **ordinador que mou coses**. Se'n demanen tres: que el fabricant digui **fins quan** en té
    cura, que **publiqui i arregli** les fallades, i una **API local** documentada, que funcioni sense el seu núvol.

!!! warning "Gairebé tot, sense provar"
    Comparativa feta amb documentació del desembre de 2026. Només hem provat dos models, Qwen4 i LTX-2.5, en un PC. Demaneu el període de suport **per escrit** abans de comprar.

## El que triaríem

| Per a | Tria | Per què |
| --- | --- | --- |
| Impressora 3D d'aula | **Prusa CORE One** | Europea, API local publicada, gestió sense núvol i butlletins de seguretat |
| Ordinador petit | **Raspberry Pi 5** | Es fabricarà com a mínim fins al gener de 2036 |
| IA amb càmera o robot | **Jetson Orin Nano** | CUDA en un equip petit; el mòdul, disponible fins al gener de 2032 |
| Robot per aprendre | **SO-101** o **Reachy Mini** | Oberts, en Python i de l'ecosistema de Hugging Face |
| Robot industrial de referència | **Universal Robots** | Desenvolupament segur certificat per un tercer, i ROS 2 |

## «LTS» vol dir coses diferents

- **Es fabrica fins al…** Podràs comprar-ne recanvis. No promet pedaços.
- **Té actualitzacions de seguretat fins al…** És el que importa per tenir-lo en xarxa.
- **LTS** és del programari: Ubuntu 26.04, o **ROS 2 Lyrical Luth**, amb suport [fins al maig de 2031](https://discourse.openrobotics.org/t/ros-2-lyrical-luth-released/55021).

La llei europea hi ajuda. Amb el [Reglament de ciberresiliència](https://commission.europa.eu/news-and-media/news/safer-and-more-secure-digital-products-2026-09-11_en), des
de l'11/9/2026 els fabricants han de notificar les vulnerabilitats explotades. Des de l'**11/12/2027**, els productes nous
hauran de tenir un període de suport, que com a norma general serà de
[cinc anys com a mínim](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=OJ%3AL_202402847).

## Impressores 3D

| Marca | Seu | API | Sense núvol | Seguretat |
| --- | --- | --- | --- | --- |
| **[Prusa](https://www.prusa3d.com/p/connect/connect-local/)** (CORE One, MK4S, XL) | **Txèquia** | [PrusaLink](https://github.com/prusa3d/Prusa-Link-Web/blob/master/spec/openapi.yaml): REST, amb especificació OpenAPI | Sí: Prusa Connect Local va al teu servidor, sense compte | Publica i arregla les fallades a les [notes de cada versió](https://github.com/prusa3d/Prusa-Firmware-Buddy/releases). Poseu-hi la **[9.2.0](https://github.com/prusa3d/Prusa-Firmware-Buddy/releases/tag/v9.2.0)** (17/12/2026) o posterior: corregeix més fallades de Wi-Fi i de certificats |
| **[UltiMaker Secure](https://ultimaker.com/3d-printers/s-series/ultimaker-secure/)** (S6 i S8) | **Països Baixos** | Cap en xarxa: només USB | Sí, no té ni Wi-Fi ni càmera | Pensada per a defensa. L'empresa té [ISO 27001](https://ultimaker.com/learn/ultimaker-achieves-iso-iec-27001-security-certification/) des de 2022 |
| **[Formlabs](https://formlabs-dashboard-api-resources.s3.amazonaws.com/formlabs-local-api-latest.html)** (resina) | Estats Units | API local, a través del programa PreForm | En part: algunes peticions demanen compte | La resina demana guants, ventilació i residus a part |
| **Bambu Lab** | **Xina** | MQTT, només en mode desenvolupador | Sí, en mode LAN | Per obrir l'API cal [activar el mode desenvolupador](https://wiki.bambulab.com/en/software/third-party-integration), que treu la verificació: si es fa, ha d'anar en una xarxa aïllada |

Diverses les va trobar [un investigador extern](https://github.com/prusa3d/Prusa-Firmware-Buddy/releases/tag/v7.0.0). Que Prusa les expliqui i les arregli **és bon senyal**: qui no en publica cap no vol dir que
no en tingui. Però vol dir també que cal actualitzar: hi ha qui sap com aprofitar-les.

**OctoPrint** afegeix una API a impressores antigues. Cal la [2.0.3 o posterior](https://octoprint.org/blog/2026/12/08/new-release-2.0.3/) (8/12/2026): abans,
qui podia pujar fitxers podia colar ordres a la impressora amb el **nom** del fitxer. Mai obert a Internet.

## Robots

| Robot | Qui el fa | API | Preu | Compte amb |
| --- | --- | --- | --- | --- |
| **[SO-101](https://github.com/TheRobotStudio/SO-ARM100)** (braç) | The Robot Studio i Hugging Face, obert | Python, amb LeRobot | Segons les peces i el venedor | S'imprimeix i es munta. **Sense període de suport**: el manteniment és teu |
| **[Reachy Mini](https://huggingface.co/blog/reachy-mini)** (sobretaula) | Pollen Robotics (**França**), de Hugging Face | Python | [399 o 499 US$](https://pollen-robotics.com/reachy-mini/), més impostos | Té càmera i micròfon: tot en local, i només amb persones que hi estiguin d'acord ([semàfor](semafor.md)) |
| **Niryo Ned2** (braç) | Niryo (**França**) | Python i ROS | Demaneu pressupost al fabricant | Pregunteu quina versió de ROS porta: ROS 1 ja no té suport |
| **[Universal Robots](https://www.universal-robots.com/articles/ur/safety/safety-paper-the-standard-we-set/)** (braç industrial) | Universal Robots (**Dinamarca**), de Teradyne | RTDE i ROS 2 | Industrial | Desenvolupament certificat IEC 62443-4-1. La certificació **del producte** encara és un objectiu per al 2027 |

!!! danger "🔒 Descartat: Unitree (G1, H1, Go2, B2)"
    El setembre de 2025 es va publicar una [fallada per Bluetooth](https://www.cve.org/CVERecord?id=CVE-2025-35027) que dona control total del robot. A l'agost
    de 2026 en van sortir [dues](https://www.cve.org/CVERecord?id=CVE-2026-76639) [més](https://www.cve.org/CVERecord?id=CVE-2026-76640) al G1 EDU, fins a la versió 1.5.2. **No hem trobat cap confirmació pública
    que estiguin corregides**. El juliol, els Estats Units van
    [barrar el pas als models nous](https://docs.fcc.gov/public/attachments/DOC-423682A1.pdf) de tots els robots mòbils fabricats a fora, no només d'aquests. Són barats i surten a molts vídeos: un bon cas per a classe, no una bona compra.

## Màquines que es controlen des de la IA

Una màquina es pot connectar a una IA de dues maneres: amb una **API**, que demana un programa teu al mig, o amb un **servidor
[MCP](l11-agents.md)**, que la IA fa servir directament. Aquí només hi ha el que publica el fabricant. **No n'hem provat cap.**

| Què | MCP del fabricant | Què hi pot fer la IA | Compte amb |
| --- | --- | --- | --- |
| **[Home Assistant](https://www.home-assistant.io/integrations/mcp_server/)** (domòtica) | Sí, inclòs | Llegir i controlar els aparells i, per defecte, **també canviar la configuració** | Té **només lectura**, però ve **apagat**: activeu-lo i trieu només les eines que calguin. L'adreça `/api/mcp/assist` se salta aquest ajust. Les aplicacions de Claude i ChatGPT hi entren des d'Internet. Cal la [2026.12.2 o posterior](https://www.home-assistant.io/blog/2026/12/11/critical-security-update-in-home-assistant-2026-12-2/), que tapa fallades crítiques |
| **[Prusa](https://www.prusa3d.com/p/prusa-mcp/)** (impressores 3D) | Sí, **beta** | Buscar models, laminar, imprimir, aturar i cancel·lar | Passa pel seu núvol, Prusa Connect. Que demani confirmació depèn del **teu assistent**, no de la impressora |
| **[Fusion](https://help.autodesk.com/cloudhelp/ENU/Fusion-MCP/files/FMCP-OVERVIEW.htm)** d'Autodesk (disseny) | Sí | Crear i canviar peces al Fusion obert | Va al teu ordinador i **no demana contrasenya**. Ha tingut una fallada crítica: vegeu el cas de sota |
| **[Blender](https://www.blender.org/lab/mcp-server/)** (3D) | Sí, del seu laboratori: **experimental** | Mirar escenes i executar Python | Ells mateixos avisen que executa el codi de la IA **sense cap protecció**. Recomanen fer-ho en una màquina virtual |
| **[Arduino Cloud](https://docs.arduino.cc/arduino-cloud/developer-tools/mcp-overview/)** (plaques) | Sí, **experimental** | Llegir sensors i [enviar valors](https://docs.arduino.cc/arduino-cloud/developer-tools/mcp-tools-reference/) a la placa | Passa pel seu núvol. Un valor enviat pot engegar un motor |
| **[Opentrons](https://docs.opentrons.com/v2/tutorial.html)** (robot de laboratori) | No n'hem trobat | Escriure un protocol en Python i **simular-lo** | El simulador va **sense tenir el robot**: res no es mou |
| **[Universal Robots](https://www.universal-robots.com/blog/testing-agentic-physical-ai-univeral-robots-cobots/)** (braços) | No n'hem trobat | Han provat quatre braços moguts per una IA | És una prova de concepte, amb un estàndard en fase de recerca i accés per sol·licitud |

Per a talladores làser i fresadores CNC només hem trobat projectes d'aficionats. Per a Bambu Lab i Formlabs n'hi ha de particulars, no del
fabricant. Segons la [regla del curs](l11-agents.md#quins-servidors-mcp-admetem), queden fora.

De tota la taula, **només Home Assistant** pot complir la regla: ve amb el producte estable i té només lectura. La resta és beta, experimental o
no té, que hàgim trobat, un mode de només lectura.

!!! example "Cas per a classe: una pàgina web entra al teu Fusion"
    Amb l'MCP de Fusion activat, n'hi havia prou de **visitar una pàgina web** maliciosa perquè executés codi al teu ordinador
    ([CVE-2026-10789](https://www.cve.org/CVERecord?id=CVE-2026-10789), gravetat 9,6 de 10). Autodesk ho va
    [corregir a la 2703.1.20](https://www.autodesk.com/trust/security-advisories/adsk-sa-2026-0008), el juny de 2026. Al desembre va arreglar
    [una altra fallada](https://www.cve.org/CVERecord?id=CVE-2026-144308) que també es feia servir des d'una pàgina web: cal la **2707.1.23** o posterior.

    La lliçó: «només escolta al meu ordinador» **no és una protecció**. El navegador també és al teu ordinador.

### Impressores de metall

En tenen, d'API, però són màquines industrials. No n'hem trobat cap amb MCP del fabricant.

| Marca | Connexió | Què permet |
| --- | --- | --- |
| **[Markforged](https://www.eiger.io/developer/spec)** (Metal X) | API web, al núvol | Mirar l'estat i la cua, i **començar una impressió**. La documentació avisa que fer-ho a distància pot ser perillós |
| **[EOS](https://www.eos.info/enablement/software/eos-system-suite)** (làser i pols) | OPC UA, API web i MQTT | Llegir l'estat i els sensors, i connectar-la amb el programari de la fàbrica |

!!! danger "🔒 No és una màquina per a l'aula"
    La pols metàl·lica es pot respirar, es pot encendre i pot **explotar**
    ([NIOSH](https://www.cdc.gov/niosh/docs/2020-114/pdfs/2020-114.pdf)). Demana una instal·lació preparada i personal format.
    Aquí hi és com a referència, no com a compra.

## Equips per executar la IA

| Equip | Disponible fins al | Per a què |
| --- | --- | --- |
| **[Raspberry Pi 5](https://www.raspberrypi.com/products/raspberry-pi-5/)** | Gener de 2036, com a mínim | Piper, Whisper `base` i models de text petits, a poc a poc |
| **[Jetson Orin Nano](https://developer.nvidia.com/embedded/lifecycle)**, 8 GB (NVIDIA) | Gener de 2032, el **mòdul**. El kit no té data | Visió en temps real, veu i models petits |
| **PC amb 32 GB de RAM i gràfica de 8 GB** | Depèn del fabricant | El millor punt de partida: text amb [Qwen4](models.md#qwen4-35b-a3b-en-un-pc-de-32-gb-amb-8-gb-de-grafica) i, amb paciència, vídeo curt amb Wan 2.2 5B |
| **PC amb gràfica de 16 a 24 GB** | Depèn del fabricant | El mateix, més de pressa, imatge amb FLUX.2 klein 4B i vídeo amb so de 5 segons amb LTX-2.5 (GGUF d'Unsloth) |
| **PC amb gràfica de 32 GB** | Depèn del fabricant | LTX-2.5 sense reduir i SAM 3D, com demana el fabricant |

### Quanta memòria cal, de debò

El fabricant diu què cal perquè vagi **bé**. Avui molts programes deixen a la RAM el que no cap a la gràfica: funciona amb menys,
però més a poc a poc.

| Model | El fabricant demana (gràfica) | Amb menys |
| --- | --- | --- |
| Qwen4 35B-A3B | [De 21 a 25 GB en total](https://unsloth.ai/docs/models/qwen4), sumant RAM i gràfica, en 4 bits | 8 GB, amb 32 de RAM |
| FLUX 3 Image Klein | [De 25 a 31 GB](https://huggingface.co/black-forest-labs/flux-3-image-klein), segons la versió | — |
| FLUX.2 klein 4B | [Uns 13 GB](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B) | — |
| Qwen-Image-2.1 | No ho hem trobat | — |
| Stable Audio 3 | Cap (Small) o uns 6,5 GB (Medium) | — |
| Wan 2.2 TI2V-5B | 24 GB | [8 GB](https://docs.comfy.org/tutorials/video/wan/wan2_2), segons ComfyUI |
| LTX-2.5 | [32 GB](https://ltx.io/blog/hardware-for-ai-video-models) | **16 GB**, amb la [versió GGUF d'Unsloth](https://unsloth.ai/docs/models/ltx-2.5): vídeos de 5 segons. Ens ha funcionat en una RTX de 16 GB. |
| TRELLIS.2 | [24 GB](https://github.com/microsoft/TRELLIS.2) | — |
| Stable Point Aware 3D | [10,5 GB](https://github.com/Stability-AI/stable-point-aware-3d), i menys en mode reduït | — |
| SAM 3D Objects | [32 GB](https://github.com/facebookresearch/sam-3d-objects/blob/main/doc/setup.md) | No ho hem trobat |

- **Només hem provat dos models:** Qwen4, en un Dell del departament, i LTX-2.5, en una RTX de 16 GB. No n'hem mesurat la velocitat. La resta surt de les fonts enllaçades.
- Un guió vol dir que **no n'hem trobat cap font de confiança**. A Internet hi ha guies que prometen molt menys: no les enllacem.
- La RAM compta tant com la gràfica: per a vídeo amb 8 GB de gràfica, mínim 32 de RAM.
- Les versions reduïdes sovint les fa la comunitat. Abans de baixar-ne cap, mireu **qui la publica** ([L5](l05-models.md)).

Per a un grup, un sol PC amb gràfica compartit com a la [L6](l06-servidor.md) surt més a compte que un equip per persona.

## Què es pot connectar amb què

| Projecte | IA local | Maquinari |
| --- | --- | --- |
| Preguntar per la temperatura o els llums de l'aula | Un model petit amb MCP, **només lectura** | Home Assistant, en un equip de la xarxa local |
| De la idea a la peça | Un model de text escriu OpenSCAD ([3D](imatge-3d.md)) | Prusa, amb PrusaLink |
| Assistent que escolta i respon | Whisper, un model petit i Piper ([lab 6](labs/lab6-veu.md)) | Raspberry Pi 5 o Reachy Mini |
| Braç que aprèn per imitació | LeRobot | SO-101 i un PC amb gràfica per entrenar |
| Avisar si una impressió falla | Visió: detectar objectes | Jetson o Raspberry Pi, amb la càmera **només** cap a la peça |

## 🔒 La IA proposa, una persona ho posa en marxa

<figure markdown="span">
  [![La IA local envia una proposta a un programa amb llista blanca; una persona l'aprova i només llavors arriba a la màquina, que és en una xarxa sense Internet](assets/images/ia-a-maquina.svg){ width="800" loading=lazy }](assets/images/ia-a-maquina.svg)
  <figcaption>El model no té mai la clau de la màquina.</figcaption>
</figure>

Una IA que mou una màquina **és un agent**. Les orientacions del Departament demanen evitar-los (OIA-10): amb alumnat, la IA fa
l'esborrany i una persona l'executa. La connexió directa, només en demostració del docent ([L11](l11-agents.md)).

- [ ] VLAN pròpia **sense sortida a Internet**. Les actualitzacions es baixen des d'un altre equip i es comproven.
- [ ] Contrasenya de fàbrica canviada i serveis que no es fan servir, apagats, inclosos Bluetooth i càmera.
- [ ] Clau d'API fora del codi i del prompt, i una de diferent per aparell.
- [ ] Llista blanca d'ordres i límits de temperatura, velocitat i zona **al programa**, no al prompt.
- [ ] **Aturada física** a l'abast. Cap ordre de la IA no la pot desactivar.
- [ ] Mai sola en marxa: calor, làser, resina i peces en moviment.

## Abans de comprar: set preguntes al proveïdor

1. Fins a quina data hi haurà actualitzacions de **seguretat**? Per escrit.
2. On publiqueu les vulnerabilitats i com us n'aviso d'una?
3. Funciona tot **sense compte ni Internet**?
4. L'API local és documentada i inclosa en el preu?
5. Què envia l'aparell, i a quin país?
6. Es pot tornar a instal·lar el microprogramari, i va signat?
7. Hi haurà recanvis d'aquí a cinc anys?

## Prova-ho (30 minuts, sense comprar res)

Trieu una impressora i un robot de les taules i contesteu les set preguntes **només amb webs oficials**. Compteu quantes queden
sense resposta. Quin dels dos posaríeu a la xarxa de l'empresa?

## Comprova què has après

??? question "Un fabricant publica 14 fallades i un altre, cap. Quin és més segur?"
    No se sap només amb això, però el primer demostra que escolta, explica i corregeix. Del segon falta informació.

??? question "«Es fabricarà fins al 2036» vol dir que tindrà pedaços fins al 2036?"
    No. Parla de fabricació. El suport de seguretat s'ha de preguntar a part, també el del sistema operatiu.

??? question "Un servidor MCP que només escolta a 127.0.0.1 és segur?"
    No n'hi ha prou. Una pàgina web oberta al mateix ordinador pot arribar-hi, com va passar amb Fusion. Cal tenir-lo al dia i
    apagar-lo quan no es fa servir.

??? question "Per què posar els límits al programa i no al prompt?"
    Perquè un prompt es pot ignorar o manipular, com al [lab 5](labs/lab5-document.md). Una comprovació al codi, no.
