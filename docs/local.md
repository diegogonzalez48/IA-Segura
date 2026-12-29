# Comparativa: eines gratuïtes en local

<p class="revisio" data-revisio="2026-12-24" data-dies="90">Última revisió: <strong>24/12/2026</strong>. Aquest contingut caduca: comproveu-lo a la font oficial. <a href="https://github.com/diegogonzalez48/IA-Segura/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    Ollama és la millor base per al curs, perquè és un servei que s'administra, s'assegura i s'audita com qualsevol altre. Jan serveix per començar sense terminal, i Open WebUI per compartir un servidor amb comptes.

| Programa | Llicència | Port | Per a què | Avís de seguretat |
| --- | --- | --- | --- | --- |
| [Ollama](https://ollama.com/) (Ollama Inc.) | MIT | 11434 | Servei de models amb API | L'API local no té autenticació. També ofereix models al núvol: cal desactivar-los. |
| [Jan](https://jan.ai/) (Menlo Research) | Apache 2.0 | 1337 | Xat d'escriptori obert | Clau d'API opcional. |
| [LM Studio](https://lmstudio.ai/) (Element Labs) | Propietària, gratuïta també a la feina | 1234 | Xat d'escriptori molt fàcil | Codi tancat. Els testimonis d'API venen desactivats. Fallades crítiques el 2026: vegeu [Fallades greus](fallades.md). |
| [Open WebUI](https://openwebui.com/) (Open WebUI Inc.) | Pròpia, amb clàusula de marca | 8080 | Web compartida amb usuaris | No és codi obert en sentit estricte: amb més de 50 usuaris no se'n pot treure la marca. |
| [AnythingLLM](https://anythingllm.com/) (Mintplex Labs) | MIT | No indicat | Preguntes sobre documents propis | Té funcions d'agent: deixeu-les apagades. |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) (ggml, de Hugging Face) | MIT | Configurable | Entendre el motor i mesurar | Cal posar-hi autenticació al davant si s'obre a la xarxa. |
| GPT4All (Nomic) | MIT | 4891 | — | Descartat: sense versions noves des del febrer de 2025. |

Empresa, país i web oficial de cada programa, a [Empreses i webs oficials](fabricants.md).

Fonts: [aplicacions locals](https://vdf.ai/blog/best-local-llm-apps/) i [documentació d'Ollama](https://docs.ollama.com/faq).

## Eines complementàries

No substitueixen les anteriors ni afegeixen hores: encaixen en lliçons i laboratoris que ja hi són. No s'han provat.

| Eina | Llicència | Per a què | On |
| --- | --- | --- | --- |
| [Salamandra i ALIA](https://langtech-bsc.gitbook.io/aina-kit/models/models-de-text) (BSC) | Apache 2.0 | Models públics amb català. ALIA té 40.000 milions de paràmetres i no cap als PC; provar Salamandra de 2B o 7B. | L5 i laboratori 1 |
| [garak](https://garak.ai/) (NVIDIA) | Apache 2.0 | Escàner de vulnerabilitats de models | L10 i C038 |
| [promptfoo](https://www.promptfoo.dev/) | MIT; propietat d'OpenAI des de març de 2026 | Proves repetibles per comparar i atacar | Laboratoris 1 i 5 |
| [Presidio](https://microsoft.github.io/presidio/) (Microsoft) | MIT | Detectar i amagar dades personals en local. Falta comprovar-ne el català. | L8 i laboratori 4 |
| [Unsloth](https://unsloth.ai/) | Apache 2.0 el nucli; AGPL 3.0 la interfície | Ajustar models amb dades pròpies, i també text, imatge, vídeo i àudio: [detall](#tot-en-un-text-imatge-video-i-audio). | L5, demostració del docent |
| [Lumo](https://lumo.proton.me/) (Proton) | Servei al núvol, amb pla gratuït | Alternativa europea que diu que no guarda registres ni entrena amb els xats. El centre n'hauria de signar el contracte i fer l'avaluació d'impacte. | L1 i L2 |

## Tot en un: text, imatge, vídeo i àudio

Ollama només treballa amb text i llegeix imatges. Si es volen **crear** imatges, vídeo o àudio amb un sol programa
(consultat el 25/12/2026, sense provar):

| Programa | Qui el fa | Punt fort | Compte amb |
| --- | --- | --- | --- |
| [Unsloth Desktop](https://unsloth.ai/docs/desktop) | Unsloth AI, empresa petita (Estats Units) | El més complet, i l'únic dels tres que també **entrena** models | És una beta. Fallades greus el 2026: [versió mínima](fallades.md) |
| [AI Playground](https://github.com/intel/ai-playground) | Intel (Estats Units) | Un fabricant gran, interfície senzilla | Cal un Intel Core Ultra o Arc; amb NVIDIA RTX, experimental. Per dins fa servir ComfyUI: no afegir-hi nodes de tercers |
| [Lemonade](https://github.com/lemonade-sdk/lemonade) | Comunitat, amb patrocini d'AMD (Estats Units) | Funciona amb equips molt diversos | El vídeo és del desembre de 2026. Sense gràfica, molt lent |

Per al dia a dia de l'alumnat, **Ollama** continua sent la tria: és més senzill i és el que s'ha provat. Aquests tres són
per a demostracions del docent. Abans de crear cares, veus o vídeos, llegiu els riscos d'[Usos i possibilitats](usos.md).

## Quin model cap a cada PC

A classe hi sol haver PC desiguals: 8, 16 o 32 GB. La mida de la descàrrega no és tota la memòria: cal deixar-hi uns quants GB més per al context, a part del sistema i de la MV.

| Equip | Model de partida | Descàrrega | Com treballar-hi |
| --- | --- | --- | --- |
| 8 GB | `granite4.2:3b` | 2,2 GB | Sense cap MV engegada, o amb navegador cap al PC del grup |
| 16 GB | `qwen3.5:4b`; `qwen3.5:9b` sense MV | 3,3 GB; 7,6 GB | Individual |
| 32 GB | `qwen3.5:9b` o `gemma4:12b` | 7,6 GB; 8,0 GB | Servidor del grup |

Font de les mides: [guia de models per memòria](https://locul.ai/blog/best-local-llm). Les de `granite4.2:3b` i `qwen3.5:4b` s'han comprovat baixant-los. El repartiment per equip és una proposta per provar. Reviseu la llicència a la fitxa de cada model.

**Límits que cal dir a classe**

- Sense targeta gràfica, la resposta és lenta i un model petit s'equivoca més.
- Ollama atén una sola petició alhora per model si no es canvia `OLLAMA_NUM_PARALLEL`: una classe sencera contra un PC fa cua.
- Molts servidors antics (per exemple, amb Opteron 6200 o 6300) no tenen AVX2, l'extensió que accelera la inferència en CPU. Tenir molta RAM hi fa cabre models grans, però no els fa ràpids.
- Local no vol dir segur: només vol dir que la responsabilitat és vostra.
