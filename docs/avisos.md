# Avisos dels models: suport, seguretat i novetats

<p class="revisio" data-revisio="2026-12-31" data-dies="30">Última revisió: <strong>31/12/2026</strong>. Aquest contingut caduca: comproveu-lo a la font oficial. <a href="https://github.com/diegogonzalez48/IA-Segura/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    **No hem trobat cap model d'IA amb suport LTS**, com el d'Ubuntu. Un model al núvol té **data de retirada**. Un model baixat no caduca,
    però ningú no t'enviarà pedaços. El que sí que s'actualitza, i sovint, és el **programa** que l'executa.

## Què dura i què no

| | Al núvol | Baixat al teu equip |
| --- | --- | --- |
| **Qui decideix quan s'acaba** | El fabricant | Tu |
| **Què passa el dia que s'acaba** | Deixa de respondre, o respon un altre model | Res: continua funcionant |
| **Seguretat** | L'arregla el fabricant | L'has d'actualitzar tu: [versions mínimes](fallades.md) |
| **Què cal apuntar** | Nom exacte i data de retirada | Nom, versió, d'on surt i identificador del fitxer |

## Models al núvol: dates oficials

| Fabricant | Pàgina oficial | Avisos d'ara |
| --- | --- | --- |
| Anthropic | [Retirades](https://platform.claude.com/docs/en/about-claude/model-deprecations) | Publica una data mínima per a cada model en servei. Claude Opus 4.5 es retira el 22/1/2027 |
| Google | [Retirades](https://ai.google.dev/gemini-api/docs/deprecations) | Des del 15/12/2026, qui demana `gemini-4-argon` rep **un altre model**, `gemini-4-carbon` |
| Mistral AI | [Models](https://docs.mistral.ai/models) | Codestral 25.08, fins al 31/12/2026. Voxtral TTS 26.03, Voxtral Mini Transcribe 2 i Mistral Large 3, fins al 30/4/2027 |
| OpenAI | [Retirades](https://developers.openai.com/api/docs/deprecations) | `gpt-image-2`, fins al 10/2/2027. [`whisper-1`, per API](https://developers.openai.com/api/docs/changelog), fins al 26/2/2027. Sora, [tancada](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation) |

**Per a un projecte:** un treball que depèn d'un model al núvol pot deixar de funcionar durant el curs. Poseu el nom del model en
**un sol lloc** de la configuració i apunteu la data al calendari.

El Whisper del [lab 6](labs/lab6-veu.md) **no** es veu afectat: és un fitxer baixat, no l'API.

## Models per baixar

Cap no té data de suport publicada, que hàgim trobat.

| Model | És l'últim? | Avís |
| --- | --- | --- |
| [Granite 4.2](https://huggingface.co/ibm-granite/granite-4.2-3b) (IBM) | Sí, dels petits | Cap de concret |
| [Gemma 4](https://ollama.com/library/gemma4) (Google) | Sí, dels petits | Cap de concret |
| [Ministral 3](https://ollama.com/library/ministral-3) (Mistral AI) | Sí, dels petits | És del desembre de 2025 |
| [Qwen3.5](https://ollama.com/library/qwen3.5) (Alibaba) | Sí, dels petits. Dels grans, Qwen4 | Cap de concret |
| [Qwen4 35B-A3B](https://unsloth.ai/docs/models/qwen4) (Alibaba) | Sí | 🔒 **[Còpia maliciosa](https://thehackernews.com/2026/12/threatsday-signal-tip-line-hijack.html)** a Hugging Face, de l'usuari `AmbreAi`. Només `Qwen` o `unsloth` |
| [LTX-2.5](https://unsloth.ai/docs/models/ltx-2.5) (Lightricks) | Sí | La versió GGUF és d'Unsloth, no del fabricant. Mireu la llicència si sou una empresa gran |
| [Wan 2.2](https://github.com/Wan-Video/Wan2.2) (Alibaba) | És l'últim que es pot baixar | Els nous són només al núvol |
| [Qwen-Image-2.1](https://github.com/QwenLM/Qwen-Image-2.1) (Alibaba) | Sí, per baixar. Al núvol, 3.5 | Només recerca i ús no comercial |
| [FLUX 3 Image Klein](https://huggingface.co/black-forest-labs/flux-3-image-klein) (Black Forest Labs) | Sí, per baixar | De 25 a 31 GB de gràfica. Ús comercial limitat |
| [Whisper large-v3-turbo](https://huggingface.co/openai/whisper-large-v3-turbo) (OpenAI) | Sí, per baixar | És de 2024. Pot inventar frases en els silencis |

«Cap de concret» vol dir que no n'hem trobat cap en fonts de confiança, no que sigui segur. Tots es poden equivocar i tots
poden obeir ordres amagades en un document: [L10](l10-atacs.md).

## 🔒 El risc sol ser al voltant del model

1. **La còpia.** Nom semblant, usuari desconegut i «sense censura»: no. Com comprovar-ho: [Models oficials](models.md).
2. **El programa.** Ollama, LM Studio o ComfyUI han tingut fallades crítiques el 2026: [versions mínimes](fallades.md).
3. **Els afegits.** Nodes, connectors i fluxos de treball d'altres persones són codi que s'executa al teu equip.

## Quines fonts acceptem

| Sí | No |
| --- | --- |
| Web, documentació i repositori del **fabricant** | Blogs que viuen de posicionar-se als cercadors |
| Registres públics: [CVE](https://www.cve.org/), [NVD](https://nvd.nist.gov/), [INCIBE-CERT](https://www.incibe.es/incibe-cert) | Comparadors de preus i llistes de «els 10 millors» |
| Autoritats: AEPD, comitè europeu, EUR-Lex, Departament | Webs sense responsable ni país |
| L'empresa de seguretat que **va trobar** la fallada | Qui només la torna a explicar |
| Premsa especialitzada coneguda, si no hi ha font oficial | Vídeos i xarxes socials |

Una prova automàtica atura la publicació si algú enllaça un domini que no és a la
[llista de dominis revisats](https://github.com/diegogonzalez48/IA-Segura/blob/main/proves/fonts.txt). Que un domini hi sigui vol dir que
l'hem mirat, no que tot el que diu sigui cert.

**La regla:** si una dada només surt en una web no oficial, no hi va. S'escriu «no ho hem trobat» o es treu.

## Prova-ho (20 minuts)

1. Trieu un model del curs i busqueu-ne la pàgina oficial, **sense fer servir els nostres enllaços**.
2. Apunteu: última versió, data i si hi ha retirada anunciada.
3. Trobeu una fallada del programa que l'executa a [cve.org](https://www.cve.org/). A quina versió s'arregla? Quina teniu instal·lada?
4. Si alguna cosa no coincideix amb aquesta pàgina, [digueu-ho](https://github.com/diegogonzalez48/IA-Segura/issues).

## Comprova què has après

??? question "Un model baixat fa un any encara funciona. És segur?"
    El model no ha canviat, però el programa que l'obre sí que ha tingut fallades. Cal actualitzar el programa.

??? question "La teva aplicació demana `gemini-4-argon` i respon igual que sempre. Tot bé?"
    No ben bé: des del 15/12/2026 qui respon és un altre model. Les proves que vau fer s'han de repetir.
