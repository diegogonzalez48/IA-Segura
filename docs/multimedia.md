# Veu, música, vídeo i imatge: comparativa

<p class="revisio" data-revisio="2026-12-31" data-dies="90">Última revisió: <strong>31/12/2026</strong>. Aquest contingut caduca: comproveu-lo a la font oficial. <a href="https://github.com/diegogonzalez48/IA-Segura/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    Hi ha centenars de webs que fan imatges, veus o cançons. Aquí només surten eines d'**empreses o centres públics
    identificats**, amb condicions publicades. A classe, primer en local, amb **veus sintètiques i sense cares de
    persones reals**.

!!! warning "Que sigui seriosa no vol dir que estigui autoritzada"
    Cap eina d'aquesta pàgina no està autoritzada pel sol fet de sortir-hi: ho decideix el [centre](normativa.md). Només hem
    provat Piper i Whisper `base`, al [lab 6](labs/lab6-veu.md). Preus, versions i condicions són del desembre de 2026.

## Com les hem triat

1. **Qui és:** empresa o centre públic amb nom, seu i web propi.
2. **Condicions:** són públiques i es poden fer servir des de la Unió Europea.
3. **Origen:** diu amb què s'ha entrenat, o bé marca el que genera.
4. **Continuïtat:** el producte és en servei i no n'han anunciat el tancament.

Ser gran no vol dir no tenir plets. Les que no passen el filtre són a [Per què no hi surten](#per-que-no-hi-surten).

## Resum: per on començar

| Vull… | En local | Al núvol, si el centre ho autoritza |
| --- | --- | --- |
| Passar veu a text | Whisper ([lab 6](labs/lab6-veu.md)) | Voxtral Transcribe 3, de proveïdor europeu |
| Llegir un text en català | Piper o Matxa | Comproveu que l'eina tingui veu catalana i escolteu-la |
| Fer una imatge | FLUX.2 klein 4B, amb bona gràfica | Adobe Firefly, si preocupen els drets |
| Fer música de fons | Stable Audio 3 | Stable Audio o Adobe Firefly |
| Fer un vídeo curt | Wan 2.2, només amb una gràfica de 24 GB | Gemini Omni o Adobe Firefly |

## Veu

### De veu a text (transcriure)

| Model | Qui el fa | On s'executa | Llicència | Compte amb |
| --- | --- | --- | --- | --- |
| [Whisper large-v3-turbo](https://huggingface.co/openai/whisper-large-v3-turbo) | OpenAI (Estats Units) | Local | MIT | Pot inventar frases quan hi ha silenci |
| [whisper-bsc-large-v3-cat](https://huggingface.co/BSC-LT/whisper-bsc-large-v3-cat) | BSC (Barcelona, públic) | Local | Mireu la fitxa | Adaptat al **català** |
| [Parakeet TDT 0.6B v3](https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3) | NVIDIA (Estats Units) | Local | [CC BY 4.0](https://www.gladia.io/blog/best-open-source-speech-to-text-models) | 25 llengües europees: comproveu si hi ha el català |
| [Voxtral Realtime](https://docs.mistral.ai/studio/audio/deprecated/speech-to-text) | Mistral AI (**França**) | Local | Apache 2.0 | 13 llengües, **sense català** |
| [Voxtral Transcribe 3](https://mistral.ai/news/voxtral-3/) | Mistral AI (**França**) | Núvol | De pagament, 0,004 US$ el minut el model Small | En versió preliminar pública. 53 llengües: comproveu el català |

### De text a veu (llegir en veu alta)

| Model | Qui el fa | On s'executa | Llicència o preu | Compte amb |
| --- | --- | --- | --- | --- |
| [Matxa v2](https://huggingface.co/BSC-LT/matxa-tts-v2-ca-multiaccent-graphemes) | BSC (Barcelona, públic) | Local | Només **ús no comercial** i recerca | Veus en **català** amb diversos accents. Per a ús comercial cal llicència dels locutors |
| [Piper](https://github.com/OHF-Voice/piper1-gpl) | Open Home Foundation (**Suïssa**), sense ànim de lucre | Local, sense gràfica | Programa GPL-3.0; cada veu té la seva llicència | La veu catalana del lab 6 és CC BY-SA 3.0: s'ha de citar |
| [Gemini TTS](https://ai.google.dev/gemini-api/docs/speech-generation) | Google (Estats Units) | Núvol | Per ús | La versió 3.8 Flash surt [entre les primeres](https://intelligence.ai/leaderboard/audio/tts) als rànquings |
| [Eleven v4](https://elevenlabs.io/) | ElevenLabs (Estats Units) | Núvol | Pla gratuït, només no comercial | **Prohibit a menors de 18 anys.** Fa servir el contingut per millorar els models si no ho desactives ([condicions per a Europa](https://elevenlabs.io/es/terms-of-use-eu)) |
| [Voxtral TTS 3](https://docs.mistral.ai/studio/audio/specs-and-limits/languages) | Mistral AI (**França**) | Núvol | Per ús | En versió preliminar pública. 35 llengües: comproveu el català |

!!! danger "🔒 Clonar una veu no és una funció més"
    Eleven i Voxtral poden imitar una veu a partir d'una mostra. En aquest curs **no es clona cap veu real**, ni la pròpia: una
    mostra de veu serveix per suplantar algú per telèfon ([L12](l12-ofensiva.md)).

## Música

| Model | Qui el fa | On s'executa | Entrenament i drets | Compte amb |
| --- | --- | --- | --- | --- |
| [Stable Audio 3](https://stability.ai/news-updates) | Stability AI (**Regne Unit**) | Tres mides en local, i núvol | Diu que tot són dades amb llicència | Model obert però **no lliure**: gratuït per a empreses de menys d'1 milió de dòlars d'ingressos |
| [Adobe Firefly](https://www.adobe.com/products/firefly.html), música i efectes | Adobe (Estats Units) | Núvol | Dades amb llicència i de domini públic | Dins del mateix web hi ha models d'altres empreses, sense aquesta garantia |
| [Eleven Music v2.5](https://elevenlabs.io/blog/music-v2-5-model) | ElevenLabs (Estats Units) | Núvol | Acords amb Merlin, Kobalt i, des del setembre de 2026, Universal | Només majors de 18 anys. Pla gratuït, no comercial |
| [Lyria 3.5](https://deepmind.google/models/lyria/) | Google (Estats Units) | Núvol | Diu que fa servir material que té dret a utilitzar | Marca d'aigua SynthID a cada pista feta amb Gemini |

Ni Google, ni ElevenLabs ni Stability AI [publiquen la llista](https://themusic.tech/news/ethical-ai-music-2026-what-companies-disclose)
completa de les dades d'entrenament. «Diu que» vol dir això: és la seva paraula.

## Imatge

El preu és per 1.000 imatges i la puntuació, de vots a cegues, tots dos segons
[Artificial Analysis](https://artificialanalysis.ai/image/leaderboard/text-to-image) el 30/12/2026. Mesura **què agrada**, no
si la imatge és correcta ni legal.

| Model | Qui el fa | On s'executa | Preu (US$) | Vots | Compte amb |
| --- | --- | --- | --- | --- | --- |
| [GPT Image 2.6](https://openai.com/) | OpenAI (Estats Units) | Núvol | 210,72 (qualitat màxima) | 1265 | Marca les imatges amb C2PA i SynthID |
| [Nano Banana 3](https://gemini.google.com/) | Google (Estats Units) | Núvol | 33,60 | 1214 | Marca d'aigua SynthID |
| [MAI-Image-2.7](https://microsoft.ai/) | Microsoft (Estats Units) | Núvol | 34,82 | 1206 | Comproveu en quins productes i països hi és |
| [FLUX 3.1 Image](https://bfl.ai/) | Black Forest Labs (**Alemanya**) | Núvol | 15 a 30 | 1183 a 1185 | Proveïdor europeu |
| [Firefly Image](https://www.adobe.com/products/firefly.html) | Adobe (Estats Units) | Núvol | Pla gratuït limitat i subscripció | Fora dels 25 primers | Entrenat amb dades amb llicència; credencials C2PA |
| [FLUX.2 klein 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B) | Black Forest Labs (**Alemanya**) | **Local** | Gratuït, Apache 2.0 | Fora dels 25 primers | Uns 13 GB de memòria gràfica. El germà gran, de 9B, **no** permet ús comercial |
| [Z-Image Turbo](https://huggingface.co/Tongyi-MAI/Z-Image-Turbo) | Alibaba (**Xina**) | **Local** | Gratuït, [Apache 2.0](https://www.thundercompute.com/blog/best-open-source-image-generation-models) | Fora dels 25 primers | Uns 16 GB. En local no envia dades al fabricant |

## Vídeo

És el més car i el que consumeix més. Per a una demostració tècnica, **grava la pantalla**: és gratis i és veritat.

| Model | Qui el fa | On s'executa | Preu | Què fa | Compte amb |
| --- | --- | --- | --- | --- | --- |
| [Gemini Omni 1.2 Flash](https://support.google.com/gemini/answer/16126339) | Google (Estats Units) | Núvol | 0,07 US$ el segon a 720p per API; a l'aplicació, cal pla de pagament | De 3 a 15 s, amb so | **No disponible per a menors de 18 anys.** A Europa no deixa editar vídeos pujats |
| [Firefly Video](https://www.adobe.com/products/firefly.html) | Adobe (Estats Units) | Núvol | Pla gratuït limitat i subscripció | Clips curts | La garantia de drets és només per als models d'Adobe |
| [Runway Gen-4.5](https://runway.com/pricing) | Runway (Estats Units) | Núvol | 125 crèdits una sola vegada; des de 15 US$ al mes | Clips i eines d'edició | Al mateix web hi ha models d'altres empreses: mireu quin trieu |
| [Wan 2.2 TI2V-5B](https://github.com/Wan-Video/Wan2.2) | Alibaba (**Xina**) | **Local** | Gratuït, Apache 2.0 | 720p a 24 imatges per segon | Demana 24 GB de memòria gràfica |
| [LTX-2.3](https://ltx.io/model) | Lightricks (**Israel**) | **Local** | Llicència pròpia: llegiu-la | Vídeo amb so | Des de 16 GB de memòria gràfica |

Preus i requisits dels models de vídeo, recollits per un [web de tercers](https://kextcache.com/best-ai-video-generator/) el
desembre de 2026: confirmeu-los al fabricant.

## 3D

D'una imatge a un model 3D, programes per dissenyar i imprimir, i el risc dels fitxers 3MF:
[D'imatge a 3D i impressió](imatge-3d.md).

## Per què no hi surten

No vol dir que siguin dolentes. Vol dir que avui no les recomanem per a un centre.

| Eina | Motiu |
| --- | --- |
| **Sora** (OpenAI) | Tancada: l'aplicació, el 26/4/2026, i l'API, el 24/9/2026. Si un web n'ofereix, desconfia'n |
| **Veo 3.1** (Google) | Google el substitueix per Gemini Omni i el retira de les seves eines |
| **Suno** | Universal i Sony la tenen demandada, i un tribunal de Múnic va donar la raó en gran part a GEMA el 31/7/2026 (sentència no ferma) |
| **Udio** | No deixa baixar el que crees, i Sony la té demandada |
| **Midjourney** | Diversos estudis de cinema la van demandar per drets d'autor |
| **Kling, Seedance, Seedream i MiniMax**, al núvol | Empreses xineses conegudes, però no hem trobat cap avaluació per a centres. Mateix criteri que amb DeepSeek |
| **HunyuanVideo 1.5** i **MiniMax H3**, en local | La llicència **exclou la Unió Europea**. Que es pugui baixar no vol dir que es pugui fer servir |
| **Kokoro**, **ACE-Step** i altres models oberts | Llicències permissives, però sense una empresa consolidada que en respongui. Per a proves pròpies, no per al centre |
| Webs que «ho tenen tot» | Revenen models d'altres. No saps qui rep el que hi puges |

## Quant ordinador cal?

| Tasca en local | Equip orientatiu |
| --- | --- |
| Transcriure i llegir en veu alta | Un PC d'aula, sense gràfica |
| Imatge | Gràfica de 12 a 16 GB |
| Vídeo | Gràfica de 16 a 24 GB, i paciència |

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
marcar el que generen. Els sistemes que ja eren al mercat [tenien fins al 2/12/2026](https://www.faegredrinker.com/en/insights/publications/2026/7/eu-ai-act-commission-confirms-transparency-code-of-practice-as-adequate-and-publishes-final-version-of-its-guidelines-on-transparency-obligations)
per posar la marca. Hi ha [icones europees](https://www.paulweiss.com/insights/client-memos/eu-finalises-transparency-rules-for-ai-generated-content)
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
