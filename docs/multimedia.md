# Veu, música, vídeo i imatge: comparativa

<p class="revisio" data-revisio="2026-12-31" data-dies="30">Última revisió: <strong>31/12/2026</strong>. Aquest contingut caduca: comproveu-lo a la font oficial. <a href="https://github.com/diegogonzalez48/IA-Segura/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    Hi ha centenars de webs que fan imatges, veus o cançons. Aquí només surten eines d'**empreses o centres públics
    identificats**, amb condicions publicades. A classe, primer en local, amb **veus sintètiques i sense cares de
    persones reals**.

!!! warning "Que sigui seriosa no vol dir que estigui autoritzada"
    Cap eina d'aquesta pàgina no està autoritzada pel sol fet de sortir-hi: ho decideix el [centre](normativa.md). Només hem
    provat Piper i Whisper `base`, al [lab 6](labs/lab6-veu.md), i LTX-2.5 en una RTX de 16 GB. Preus, versions i condicions són del desembre de 2026.

## Com les hem triat

1. **Qui és:** empresa o centre públic amb nom, seu i web propi.
2. **Condicions:** són públiques i es poden fer servir des de la Unió Europea.
3. **Origen:** diu amb què s'ha entrenat, o bé marca el que genera.
4. **Continuïtat:** el producte és en servei i no n'han anunciat el tancament.

Al núvol, mira abans [què fan amb el que hi puges](#que-fan-amb-el-que-hi-puges). Els webs que revenen models d'altres són a part:
[Compte amb els intermediaris](#compte-amb-els-intermediaris).

Ser gran no vol dir no tenir plets. Les que no passen el filtre són a [Per què no hi surten](#per-que-no-hi-surten).

## L'últim no sempre és el que toca

Al costat de cada model hi ha la **data de sortida**. Quan l'últim té un problema, hi posem també l'anterior i diem per què:

| Família | L'últim | Per què pot no servir | Alternativa |
| --- | --- | --- | --- |
| **LTX** | LTX-2.5 (agost de 2026) | Sí, en una gràfica de **16 GB** amb la [versió GGUF d'Unsloth](https://unsloth.ai/docs/models/ltx-2.5): vídeos de 5 segons. El fabricant en demana 32 | Wan 2.2 5B, des de 8 GB |
| **Qwen-Image** | 3.5, sortida el **30/12/2026**, només al núvol. Per baixar, la 2.1 (setembre de 2026) | La 2.1 és **només per a recerca i ús no comercial** | Qwen-Image-2512, Apache 2.0 |
| **FLUX** | 3.1 (desembre de 2026), només al núvol. Per baixar, FLUX 3 Image Klein (octubre de 2026) | Demana de 25 a 31 GB de gràfica, i l'ús comercial és només per a qui ingressa menys de 5 milions de dòlars l'any | FLUX.2 klein 4B, Apache 2.0 |
| **Wan** | HappyWan (desembre de 2026) | **Des de la 2.5, Alibaba ja no deixa baixar els models** | Wan 2.2, l'últim que es pot baixar |

Fins quan dura cada model i quins avisos té: [Avisos dels models](avisos.md).

Un model de fa un any pot ser la tria correcta. El que no s'hi val és triar-lo **sense saber** que n'hi ha un de més nou.

## Resum: per on començar

| Vull… | En local | Al núvol, si el centre ho autoritza |
| --- | --- | --- |
| Passar veu a text | Whisper ([lab 6](labs/lab6-veu.md)) | Voxtral Transcribe 3.1, europeu i **amb català** |
| Llegir un text en català | Piper o Matxa | Voxtral TTS 3, europeu i amb veu catalana |
| Fer una imatge | FLUX.2 klein 4B, amb uns 13 GB de gràfica | Adobe Firefly, si preocupen els drets |
| Fer música de fons | Stable Audio 3 | Stable Audio o Adobe Firefly |
| Fer un vídeo curt | Wan 2.2 5B, amb gràfica de 8 GB, o LTX-2.5 (GGUF d'Unsloth), amb una de 16 GB | Gemini Omni o Adobe Firefly |

## Veu

### De veu a text (transcriure)

| Model | Qui el fa | On s'executa | Llicència | Compte amb |
| --- | --- | --- | --- | --- |
| [Whisper large-v3-turbo](https://huggingface.co/openai/whisper-large-v3-turbo) (2024) | OpenAI (Estats Units) | Local | MIT | Ja no és dels més precisos, però entén el **català**. Pot inventar frases quan hi ha silenci |
| [whisper-bsc-large-v3-cat](https://huggingface.co/BSC-LT/whisper-bsc-large-v3-cat) i [whisper-large-v3-LoS](https://huggingface.co/BSC-LT/whisper-large-v3-LoS) (2026) | BSC (Barcelona, públic) | Local | Mireu la fitxa | El primer, entrenat amb 4.700 h en **català**. La [normativa d'IA del CTTI](https://canigo.ctti.gencat.cat/arquitectura/IA/normativa_IA_CTTI/notes/v3.2_notes_versio_normativa_IA_CTTI/) permet als projectes de la Generalitat, amb restriccions, una altra variant: `whisper-large-v3-ca-3catparla` |
| [Cohere Transcribe 2](https://cohere.com/blog/transcribe-2) (desembre de 2026) | Cohere (**Canadà**) | Local i núvol | Apache 2.0 | El model obert més precís del seu rànquing. 14 llengües, **sense català** |
| [Nemotron 3.5 Transcribe](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B) (octubre de 2026) | NVIDIA (Estats Units) | Local, en un servidor | OpenMDW 1.1 | 40 llengües, **sense català**. El fabricant el prova amb una gràfica de 80 GB: no és per a un PC |
| [Voxtral Realtime](https://docs.mistral.ai/studio/audio/deprecated/speech-to-text) (2026) | Mistral AI (**França**) | Local | Apache 2.0 | 13 llengües, **sense català** |
| [Voxtral Small Transcribe 3.1](https://docs.mistral.ai/models/voxtral-small-transcribe-3-1) (finals de 2026) | Mistral AI (**França**) | Núvol | De pagament; la 3.0 costa 0,004 US$ el minut | 54 llengües. **Té català**, i el fabricant diu que [hi és dels millors](https://mistral.ai/news/voxtral-transcribe-3-tech-deep-dive/) |

### De text a veu (llegir en veu alta)

| Model | Qui el fa | On s'executa | Llicència o preu | Compte amb |
| --- | --- | --- | --- | --- |
| [Matxa v2](https://huggingface.co/BSC-LT/matxa-tts-v2-ca-multiaccent-graphemes) | BSC (Barcelona, públic) | Local | Només **ús no comercial** i recerca | Veus en **català** amb diversos accents. Per a ús comercial cal llicència dels locutors |
| [Piper](https://github.com/OHF-Voice/piper1-gpl) | Open Home Foundation (**Suïssa**), sense ànim de lucre | Local, sense gràfica | Programa GPL-3.0; cada veu té la seva llicència | La veu catalana del lab 6 és CC BY-SA 3.0: s'ha de citar |
| [Magpie Multilingual](https://huggingface.co/nvidia/magpie_tts_multilingual_357m) (juliol de 2026) | NVIDIA (Estats Units) | Local | Llicència pròpia, permet ús comercial | **No clona veus**: només en porta de fixes. 12 llengües, **sense català** |
| [Gemini 3.8 Flash TTS](https://ai.google.dev/gemini-api/docs/speech-generation) (2026) | Google (Estats Units) | Núvol | Per ús | Google retira sovint les versions anteriors: vegeu els [avisos](avisos.md) |
| [Eleven v4](https://elevenlabs.io/) (2026) | ElevenLabs (Estats Units) | Núvol | Pla gratuït, només no comercial | **Prohibit a menors de 18 anys.** Fa servir el contingut per millorar els models si no ho desactives ([condicions per a Europa](https://elevenlabs.io/es/terms-of-use-eu)) |
| [Voxtral TTS 3](https://mistral.ai/news/voxtral-3/) (octubre de 2026) | Mistral AI (**França**) | Núvol | Per ús | Porta una **veu en català** ja feta. També clona veus: no ho feu servir. Versió preliminar pública |

!!! danger "🔒 Clonar una veu no és una funció més"
    Eleven i Voxtral poden imitar una veu a partir d'una mostra. En aquest curs **no es clona cap veu real**, ni la pròpia: una
    mostra de veu serveix per suplantar algú per telèfon ([L12](l12-ofensiva.md)).

## Música

| Model | Qui el fa | On s'executa | Entrenament i drets | Compte amb |
| --- | --- | --- | --- | --- |
| [Stable Audio 3](https://github.com/Stability-AI/stable-audio-3) (maig de 2026) | Stability AI (**Regne Unit**) | Local: els Small, **sense gràfica**; el Medium, amb uns 6,5 GB. El Large, al núvol. Fa música **sense veu cantada** | Diu que tot són dades amb llicència | Model obert però **no lliure**: gratuït per a empreses de menys d'1 milió de dòlars d'ingressos |
| [Adobe Firefly](https://www.adobe.com/products/firefly.html), música i efectes | Adobe (Estats Units) | Núvol | Dades amb llicència i de domini públic | Dins del mateix web hi ha models d'altres empreses, sense aquesta garantia |
| [Eleven Music v2.5](https://elevenlabs.io/blog/music-v2-5-model) (setembre de 2026) | ElevenLabs (Estats Units) | Núvol | Acords amb Merlin, Kobalt i, des del setembre de 2026, Universal | Només majors de 18 anys. Pla gratuït, no comercial |
| [Lyria 3.5](https://deepmind.google/models/lyria/) (setembre de 2026) | Google (Estats Units) | Núvol | Diu que fa servir material que té dret a utilitzar | Marca d'aigua SynthID a cada pista feta amb Gemini |

No hem trobat que Google, ElevenLabs o Stability AI publiquin la llista
completa de les dades d'entrenament. «Diu que» vol dir això: és la seva paraula.

## Imatge

El preu és per 1.000 imatges i la puntuació, de vots a cegues, tots dos segons
[Artificial Analysis](https://artificialanalysis.ai/image/leaderboard/text-to-image) el 30/12/2026. Mesura **què agrada**, no
si la imatge és correcta ni legal.

| Model | Qui el fa | On s'executa | Preu (US$) | Vots | Compte amb |
| --- | --- | --- | --- | --- | --- |
| [GPT Image 2.6](https://openai.com/) (novembre de 2026) | OpenAI (Estats Units) | Núvol | 210,72 (qualitat màxima) | 1265 | Marca les imatges amb C2PA i SynthID |
| [Nano Banana 3](https://gemini.google.com/) (desembre de 2026) | Google (Estats Units) | Núvol | 33,60 | 1214 | Marca d'aigua SynthID |
| [MAI-Image-2.7](https://microsoft.ai/) (novembre de 2026) | Microsoft (Estats Units) | Núvol | 34,82 | 1206 | En [versió prèvia](https://microsoft.ai/news/introducing-mai-image-2-7/) a Microsoft Foundry, que demana un compte tècnic |
| [FLUX 3.1 Image](https://bfl.ai/) (desembre de 2026) | Black Forest Labs (**Alemanya**) | Núvol | 15 a 30 | 1183 a 1185 | Proveïdor europeu, però ⚠ pot entrenar amb el que hi puges. Només majors de 18 anys |
| [Qwen-Image-3.5](https://www.alibabacloud.com/help/en/model-studio/qwen-image-3-5) (**30/12/2026**) | Alibaba (**Xina**) | Núvol | 12,00 | 1190 | L'últim Qwen. Edita una imatge moltes vegades sense espatllar-la. Per API no entrena sense permís; al xat web, ⚠ sí |
| [Seedream 5.5](https://docs.byteplus.com/en/docs/ModelArk/model-release-announcement) (octubre de 2026) | ByteDance (**Xina**) | Núvol, per API | No l'hem comprovat | No l'hem comprovat | Separa una imatge en capes. Cal un compte tècnic de BytePlus |
| [Firefly Image 5](https://www.adobe.com/products/firefly.html) (març de 2026) | Adobe (Estats Units) | Núvol | Pla gratuït limitat i subscripció | Fora dels 25 primers | Entrenat amb dades amb llicència; credencials C2PA |
| [FLUX 3 Image Klein](https://huggingface.co/black-forest-labs/flux-3-image-klein) (octubre de 2026) | Black Forest Labs (**Alemanya**) | **Local** | Gratuït, amb llicència pròpia | Fora dels 25 primers | Segons la fitxa, demana **de 25 a 31 GB** de gràfica. Cal acceptar la llicència amb un compte |
| [Qwen-Image-2.1](https://github.com/QwenLM/Qwen-Image-2.1) (setembre de 2026) | Alibaba (**Xina**) | **Local** | Gratuït, **només recerca i ús no comercial** | 1040 a l'octubre: llavors, el primer dels oberts | Va bé per escriure text dins de la imatge. No per a feines d'empresa. Memòria: [taula](maquinari.md#quanta-memoria-cal-de-debo) |
| [FLUX.2 klein 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B) (gener de 2026) | Black Forest Labs (**Alemanya**) | **Local** | Gratuït, Apache 2.0 | Fora dels 25 primers | Anterior, però amb llicència lliure. Uns 13 GB |
| [Z-Image Turbo](https://huggingface.co/Tongyi-MAI/Z-Image-Turbo) (2025) | Alibaba (**Xina**) | **Local** | Gratuït, Apache 2.0 | Fora dels 25 primers | Anterior, amb llicència lliure. Uns 16 GB. En local no envia dades al fabricant |

## Vídeo

És el més car i el que consumeix més. Per a una demostració tècnica, **grava la pantalla**: és gratis i és veritat.

| Model | Qui el fa | On s'executa | Preu | Què fa | Compte amb |
| --- | --- | --- | --- | --- | --- |
| [Gemini Omni 1.2 Flash](https://support.google.com/gemini/answer/16126339) (novembre de 2026) | Google (Estats Units) | Núvol | [0,07 US$ el segon](https://ai.google.dev/gemini-api/docs/pricing) a 720p, per API | De 3 a 10 s, amb so; fins a 15 amb el pla més car o per API | **No disponible per a menors de 18 anys.** A Europa hi ha [límits amb els vídeos pujats](https://ai.google.dev/gemini-api/docs/omni) |
| [HappyWan](https://www.alibabacloud.com/help/en/model-studio/happywan) (desembre de 2026) | Alibaba (**Xina**) | Núvol, per API | Des de 0,04 US$ el segon a Frankfurt o 0,05 a Singapur, a 480p | Fins a 45 s, amb so | L'últim Wan. Cal un compte tècnic d'Alibaba Cloud: no és una aplicació per a l'alumnat |
| [Kling 4.5 Preview](https://kling.ai/release-note/release-notes/Kling_4_5_Preview) (14/12/2026) | Kling AI, de Kuaishou (**Xina**) | Núvol | [API per unitats](https://kling.ai/dev/pricing): no n'hem confirmat el preu en dòlars | Fins a 45 s, amb so | Versió prèvia: la completa encara no té data. ⚠ Pot entrenar amb el que hi puges |
| [Seedance 2.6](https://docs.byteplus.com/en/docs/ModelArk/model-release-announcement) (desembre de 2026) | ByteDance (**Xina**) | Núvol, per API | No l'hem comprovat | Vídeo a partir de text i imatges | Cal un compte tècnic de BytePlus |
| [Firefly Video](https://www.adobe.com/products/firefly.html) (2025) | Adobe (Estats Units) | Núvol | Pla gratuït limitat i subscripció | Clips curts | La garantia de drets és només per als models d'Adobe |
| [Runway Gen-4.5](https://runway.com/pricing) (desembre de 2025) | Runway (Estats Units) | Núvol | 125 crèdits una sola vegada; des de 15 US$ al mes | Clips i eines d'edició | Al mateix web hi ha models d'altres empreses: mireu quin trieu. ⚠ Pot entrenar amb el que hi puges |
| [LTX-2.5](https://ltx.io/model/open-source) (agost de 2026) | Lightricks (**Israel**) | **Local** i núvol | Gratuït per a entitats amb menys de 10 milions de dòlars d'ingressos l'any | Vídeo **amb so**, fins a 4K | L'opció oberta més nova que es pot fer servir a Europa. El fabricant demana una NVIDIA de 32 GB, però la [versió GGUF d'Unsloth](https://unsloth.ai/docs/models/ltx-2.5) va amb **16 GB**, en vídeos de fins a 5 segons. Més detall: [mireu la taula](maquinari.md#quanta-memoria-cal-de-debo) |
| [Wan 2.2 TI2V-5B](https://github.com/Wan-Video/Wan2.2) (2025) | Alibaba (**Xina**) | **Local** | Gratuït, Apache 2.0 | 720p a 24 imatges per segon, sense so | L'últim Wan que es pot baixar. El fabricant demana 24 GB, però amb ComfyUI [hi ha prou amb 8](https://docs.comfy.org/tutorials/video/wan/wan2_2) |
| [LTX-2.3](https://github.com/Lightricks/LTX-2) (2026) | Lightricks (**Israel**) | **Local** | Llicència pròpia: llegiu-la | Vídeo amb so | L'anterior, més lleuger |

Preus del desembre de 2026. Canvien sovint: confirmeu-los al web del fabricant, enllaçat a cada fila.

## 3D

D'una imatge a un model 3D, programes per dissenyar i imprimir, i el risc dels fitxers 3MF:
[D'imatge a 3D i impressió](imatge-3d.md).

## Què fan amb el que hi puges?

Les mateixes tres preguntes per a tots els serveis **al núvol** d'aquesta pàgina i de la de [3D](imatge-3d.md), **siguin del país que
siguin**. Hem mirat les condicions oficials el 31/12/2026.

| Servei | Entrena amb el que hi puges? | On són les dades? | Edat mínima |
| --- | --- | --- | --- |
| **Adobe**: Firefly, d'imatge, música i vídeo | [No](https://www.adobe.com/ai/overview/firefly/gen-ai-approach.html) | [Estats Units](https://www.adobe.com/cc-shared/assets/pdf/trust-center/ungated/whitepapers/creative-cloud/adobe-partner-models-security-fact-sheet.pdf), siguis on siguis | [13 anys](https://www.adobe.com/legal/terms.html) per al compte; [18](https://www.adobe.com/go/adobe-gen-ai-addl-terms) per als models d'altres empreses |
| **Microsoft**: MAI-Image, per Foundry | [No](https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/openai/data-privacy) | Es pot calcular en [qualsevol regió](https://learn.microsoft.com/en-us/azure/microsoft-discovery/concept-model-deployment-data-residency) on hi hagi el model | No ho hem trobat |
| **Alibaba Cloud**: HappyWan i Qwen-Image, per API | [No, sense permís teu](https://www.alibabacloud.com/help/en/model-studio/data-retention-policy). Ho guarda fins a 30 dies | [Tries la regió](https://www.alibabacloud.com/help/en/model-studio/regions). N'hi ha una a Frankfurt, però el càlcul es pot fer fora de la Unió Europea | No ho hem trobat |
| **BytePlus**: Seedance i Seedream | [No, sense permís teu](https://docs.byteplus.com/en/docs/legal/docs-service-specific-terms), per API. A les proves del web, [sí, si no ho desactives](https://docs.byteplus.com/en/docs/legal/AI_Models_FAQ) | [Malàisia, Indonèsia o Unió Europea](https://docs.byteplus.com/en/docs/ModelArk/BytePlus_ModelArk_Data_Processing) | No ho hem trobat |
| **Google**: Gemini Omni, Nano Banana, Lyria i veu | Aplicació amb compte personal: [sí, si l'historial és actiu](https://support.google.com/gemini/answer/13594961). Compte de centre: [no, sense permís](https://support.google.com/a/answer/15706919). API, a Europa: [no](https://ai.google.dev/gemini-api/terms) | API: [qualsevol país](https://ai.google.dev/gemini-api/terms) on Google tingui instal·lacions | 18 anys per a l'API, el vídeo i [Nano Banana 3](https://support.google.com/gemini/answer/14286560) |
| **OpenAI**: GPT Image | ChatGPT personal: [sí, si no ho desactives](https://help.openai.com/en/articles/5722486-how-your-data-is-used-to-improve-model-performance). API i ChatGPT Edu: no | [Estats Units](https://openai.com/policies/eu-privacy-policy/) i altres països | [13 anys](https://openai.com/policies/eu-terms-of-use/), amb permís dels pares fins als 18 |
| **Mistral**: Voxtral | [Pot fer-ho](https://help.mistral.ai/en/articles/455207-can-i-opt-out-of-my-input-or-output-data-being-used-for-training). Es desactiva al tauler, i l'API té un botó a part | [Unió Europea](https://help.mistral.ai/en/articles/347629-where-do-you-store-my-data-or-my-organization-s-data) per defecte; algunes funcions en poden sortir una estona | [13 anys](https://legal.mistral.ai/terms/eu-consumers-terms-of-service/) per a l'aplicació, amb permís dels pares si cal. L'API és només per a empreses |
| **ElevenLabs**: veu i música | [Sí, si no ho desactives](https://elevenlabs.io/terms-of-use-eu) | [Estats Units](https://elevenlabs.io/docs/product-guides/administration/data-residency). A la Unió Europea, només amb el pla d'empresa | 18 anys |
| **Stability AI**: Stable Audio al web | [Pot fer-ho](https://stability.ai/privacy-center). Es desactiva al compte | [Fora de la Unió Europea](https://stability.ai/privacypolicy), també als Estats Units | [13 anys](https://stability.ai/terms-of-service) per a l'àudio, o més si ho diu la llei del país |
| **Cohere**: Transcribe | [Pot fer-ho](https://cohere.com/enterprise-data-commitments). Es desactiva al tauler | No ho hem trobat | [No és per a menors](https://cohere.com/privacy) ni per a ús personal |
| ⚠ **Black Forest Labs**: FLUX 3.1 | Sí. Al web, per evitar-ho [cal escriure un correu](https://bfl.ai/legal/terms-of-service). A les [condicions de l'API per a la Unió Europea](https://bfl.ai/legal/eu-api-service-terms) no hi hem trobat com | [Poden sortir](https://bfl.ai/legal/privacy-policy) de la Unió Europea, amb garanties | [18 anys](https://bfl.ai/legal/terms-of-service) |
| ⚠ **Meshy**: 3D | [Pot fer-ho](https://help.meshy.ai/en/articles/15724182-is-meshy-safe-and-private-data-and-training-faq), amb dades anonimitzades. Per evitar-ho, cal escriure un correu | Estats Units | [14 anys](https://www.meshy.ai/terms-of-use), amb permís dels pares fins als 18 |
| ⚠ **Qwen**, al xat web | [Sí](https://qwen.ai/privacypolicy), després de treure'n la identitat. No hem trobat com evitar-ho | Singapur | [18 anys](https://chat.qwen.ai/legal-agreement/privacy-policy) |
| ⚠ **Runway** | [Sí](https://runway.com/terms-of-use) (apartat 4.4), i no hi hem trobat com evitar-ho. El [contracte d'empresa](https://runway.com/enterprise) ho exclou | [Estats Units](https://runway.com/privacy-policy) i altres països | 13 anys, amb permís dels pares fins als 18 |
| ⚠ **Kling** | [Sí](https://kling.ai/docs/user-policy) (apartat 4.7). Per evitar-ho, cal escriure al seu correu de suport | [Singapur](https://kling.ai/docs/privacy-policy) | 13 anys a les condicions, [16](https://kling.ai/docs/privacy-policy) a la política de privacitat |

El **⚠** vol dir que pot entrenar amb el que hi puges i que no hi hem trobat cap botó per evitar-ho. No depèn del país: n'hi ha
d'Alemanya, dels Estats Units i de la Xina.

El que fas **en local** no surt del teu ordinador: Whisper, Piper, Matxa, Stable Audio 3 Small, FLUX.2 klein, Wan 2.2 o LTX-2.5.

!!! warning "Que no entreni no vol dir que serveixi per a l'aula"
    Fora de la Unió Europea, les dades personals necessiten garanties: ho decideix el [centre](normativa.md). En cap d'aquests
    serveis no hi pugis cares, veus ni dades de l'alumnat.

## Compte amb els intermediaris

Un intermediari és un web que ven, en una sola subscripció, models de moltes empreses. Surt còmode, però no és qui fa el model.

!!! danger "🔒 El que hi puges passa per dues empreses"
    El rep l'intermediari i, sovint, també qui executa el model que tries. Has de llegir **dues condicions**, i poden canviar
    només perquè has triat un altre model de la llista. Cap no surt a les nostres recomanacions.

No són tots iguals. Aquests són alguns dels coneguts, amb les mateixes preguntes de sempre:

| Intermediari | Hi entrena? | On van les dades? | Edat mínima |
| --- | --- | --- | --- |
| ⚠ **Higgsfield**: imatge i vídeo | [Sí](https://higgsfield.ai/terms-of-use-agreement) (apartat 4.4), llevat dels contractes d'empresa. Només s'atura si esborres el contingut o el compte, i el que ja ha fet servir no es pot treure | [Estats Units](https://higgsfield.ai/privacy-policy) i altres països, i a l'empresa del model | 18 anys |
| **Krea**: imatge i vídeo | Les [condicions generals](https://www.krea.ai/terms), del 2024, no ho diuen. Al [pla d'empresa](https://www.krea.ai/business-terms), no | [Estats Units](https://www.krea.ai/privacy) | [18 anys](https://www.krea.ai/privacy) |
| **Magnific**, abans Freepik (Màlaga): imatge, vídeo i àudio | [No](https://www.magnific.com/legal/privacy) amb imatges i veus. Els textos els pot fer servir per millorar el servei | A l'empresa del model, que les pot guardar [fins a 30 dies](https://www.magnific.com/legal/privacy). Algunes són fora de la Unió Europea | Majors d'edat |
| **OpenRouter**: text, imatge, veu i vídeo | Ell, [no](https://openrouter.ai/privacy). Alguns proveïdors, sí: es poden [bloquejar](https://openrouter.ai/docs/guides/privacy/provider-logging) a la configuració | Estats Units i altres països. Només a la Unió Europea, amb [pla d'empresa](https://openrouter.ai/docs/guides/privacy/provider-logging) | [18 anys](https://openrouter.ai/terms) |
| **Poe** (Quora): xats i imatge | Els robots fets per tercers [poden fer-ho](https://poe.com/pages/privacy-center) | A l'empresa del model i, de vegades, a qui ha fet el robot | [13 anys](https://poe.com/pages/tos) |

El ⚠ vol dir el mateix que a la taula de dalt. De **Higgsfield**, a més,
[Forbes](https://www.forbes.com/sites/rashishrivastava/2026/02/11/racist-videos-and-payment-problems-the-dark-side-of-this-ai-startups-super-fast-growth/)
va explicar el febrer de 2026 que havia enviat a creadors vídeos racistes i falsificacions de famosos sense permís. L'empresa va dir
que era un error.

Abans de fer-ne servir un:

1. Mira si el model és al **web del fabricant**. Si hi és, ves-hi directament.
2. Si no, llegeix què diu l'intermediari i què diu l'empresa del model.
3. Res de cares, veus ni dades de l'alumnat.

Una eina pròpia també pot fer d'intermediària: Adobe Firefly ofereix [models d'altres empreses](https://www.adobe.com/go/adobe-gen-ai-addl-terms),
amb condicions a part, i Hugging Face, [proveïdors que els executen](hugging-face.md#inference-providers-sexecuta-al-nuvol).

## Per què no hi surten

No vol dir que siguin dolentes. Vol dir que avui no les recomanem per a un centre. Algunes surten a les taules igualment, perquè són
de les més noves i val la pena saber que existeixen.

| Eina | Motiu |
| --- | --- |
| **Sora** (OpenAI) | [Tancada](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation): l'aplicació, el 26/4/2026, i l'API, el 24/9/2026. Si un web n'ofereix, desconfia'n |
| **Veo 3.1** (Google) | Google [el va apagar](https://ai.google.dev/gemini-api/docs/video) a l'API de Gemini el 22/10/2026 i recomana Gemini Omni |
| **Suno** | Un tribunal de Múnic va [donar la raó a GEMA](https://www.gema.de/de/w/suno-entscheidung-2026), l'entitat d'autors alemanya, el 31/7/2026: s'havia entrenat amb cançons sense llicència |
| **Udio** | No n'hem pogut comprovar les condicions en cap font oficial |
| **Midjourney** | [Disney, Universal i Warner](https://techcrunch.com/2026/07/04/midjourney-wants-hollywood-studios-to-reveal-the-details-of-their-ai-usage/) la van demandar per drets d'autor |
| **FLUX 3.1, Kling, Meshy i Runway**, al núvol i amb compte normal | Poden entrenar amb el que hi puges: vegeu [la taula](#que-fan-amb-el-que-hi-puges). FLUX, **en local**, sí que hi surt |
| **MiniMax** (Hailuo), al núvol | Ni les [condicions](https://hailuoai.video/doc/terms-of-service.html) ni la [política de privacitat](https://hailuoai.video/doc/privacy-policy.html) no aclareixen si entrena amb el que hi puges. Edat mínima, 16 anys |
| **HunyuanVideo 1.5** i **MiniMax H3**, en local | La llicència ([Hunyuan](https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5/blob/main/LICENSE), [MiniMax](https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE)) **exclou la Unió Europea**. Que es pugui baixar no vol dir que es pugui fer servir |
| **Kokoro** i **ACE-Step** | Bons i amb llicència permissiva. No els hem inclòs perquè els fan un autor particular i un equip petit, i no hem trobat qui en garanteix el manteniment |

## Quant ordinador cal?

| Tasca en local | Equip orientatiu |
| --- | --- |
| Transcriure i llegir en veu alta; música amb Stable Audio 3 Small | Un PC d'aula, sense gràfica |
| Imatge | Gràfica de 16 GB, amb FLUX.2 klein 4B. FLUX 3 Image Klein en demana de 25 a 31 |
| Vídeo | Des de 8 GB amb molta RAM i paciència. Còmode, a partir de 24 |

El detall per model, amb el que demana el fabricant, a
[Maquinari](maquinari.md#quanta-memoria-cal-de-debo).

Els models es baixen del compte oficial, en `safetensors`, com a la [L5](l05-models.md). Molts tutorials fan instal·lar
extensions de desconeguts: s'executen amb els teus permisos, com qualsevol programa.

## Com es demostra que un contingut és fet amb IA

| Sistema | Què és | Què no diu |
| --- | --- | --- |
| **C2PA** (*Content Credentials*) | Una fitxa signada dins del fitxer: qui l'ha fet i amb què | La signatura prova **qui signa**, no que l'escena sigui certa. Una càmera també pot signar: cal llegir què hi diu. Una captura de pantalla la perd |
| **SynthID** | Una marca invisible dins de la imatge, l'àudio o el vídeo. La fan servir Google i OpenAI, entre d'altres | Només detecta els generadors que la posen |
| **Etiqueta visible** | «Imatge generada amb IA» | Es pot retallar |

<figure markdown="span">
  [![Taula: C2PA es perd en una captura, SynthID pot resistir i l'etiqueta visible es pot retallar](assets/images/marques-origen.svg){ width="800" loading=lazy }](assets/images/marques-origen.svg)
  <figcaption>Orientatiu: depèn del programa i de com es comparteixi el fitxer.</figcaption>
</figure>

!!! danger "🔒 «No s'hi ha trobat res» no vol dir «és real»"
    Les marques es poden perdre o esborrar, i molts models no en posen. Els verificadors serveixen per confirmar que **sí** que
    és IA, mai per garantir que no ho és. Per a una petició sospitosa, el [segon canal](l12-ofensiva.md#el-segon-canal).

**La norma.** Des del 2/8/2026, qui publica una falsificació versemblant ha de dir que és artificial, i els proveïdors han de
marcar el que generen. Els sistemes que ja eren al mercat [tenien quatre mesos més](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=OJ%3AL_202601744), fins al 2/12/2026,
per posar la marca. Hi ha [icones europees](https://digital-strategy.ec.europa.eu/en/policies/eu-icons-labelling-ai-generated-content)
per a l'etiqueta. Més, a [Normativa](normativa.md).

## Abans de publicar

- [ ] L'eina està autoritzada i compleixo l'edat mínima.
- [ ] No hi surt la cara ni la veu de cap persona real, ni un personatge o una marca d'algú altre.
- [ ] He llegit si el pla gratuït permet l'ús que en vull fer.
- [ ] He posat «Generat amb IA», l'eina i la data. A la música i les veus, també la citació que demana la llicència.
- [ ] Els textos, xifres i esquemes de dins de la imatge són correctes. Un esquema de xarxa no es fa amb un generador
      d'imatges: es dibuixa amb una eina de diagrames.

## Prova-ho (25 minuts, sense compte per a l'alumnat)

El docent projecta sis fitxers: tres de generats i tres de reals, sense persones identificables.

1. Cadascú vota a ull quins són generats. Compteu els encerts.
2. El docent en puja un parell a [openai.com/verify](https://openai.com/verify), que només reconeix el que ha fet OpenAI.
3. Feu una captura de pantalla d'un dels generats i repetiu-ho. Què s'ha perdut?
4. Escriviu una frase per a `empresa.lab`: què pot demostrar un verificador i què no.

## Comprova què has après

??? question "Un model es pot baixar gratis. El puc fer servir a l'empresa?"
    Depèn de la llicència. Matxa no permet ús comercial, Stable Audio 3 té un límit d'ingressos i HunyuanVideo exclou Europa.

??? question "El verificador no troba cap marca en un vídeo del director. És autèntic?"
    No se sap. Pot ser un generador que no marca, o un fitxer que ha perdut la marca. Es truca al director pel número de sempre.

??? question "Per què Adobe Firefly no té la mateixa garantia amb tots els models?"
    Perquè el web també ofereix models d'altres empreses. El que Adobe diu de les dades d'entrenament val per als seus.
