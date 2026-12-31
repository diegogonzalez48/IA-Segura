# Models oficials i com verificar-los

<p class="revisio" data-revisio="2026-12-31" data-dies="90">Última revisió: <strong>31/12/2026</strong>. Aquest contingut caduca: comproveu-lo a la font oficial. <a href="https://github.com/diegogonzalez48/IA-Segura/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    El primer model del curs és Granite 4.2 d'IBM: és petit, el fabricant en publica el fitxer GGUF i el repositori original porta signatura criptogràfica. Cap segell certifica que un model sigui segur: només diu **qui l'ha publicat**, com a Docker Hub.

## Models recomanats

| Ordre | Model i fabricant | Ordre a Ollama i mida | Repositori original | Per què i límit |
| --- | --- | --- | --- | --- |
| 1 | Granite 4.2 (IBM) | [`granite4.2:3b`](https://ollama.com/library/granite4.2), 2,2 GB; `granite4.2:8b`, 5,3 GB | [`ibm-granite`](https://huggingface.co/ibm-granite/granite-4.2-3b) | Apache 2.0. [Porta un fitxer de signatura `model.sig`](https://www.university-365.com/post/granite-4-2-3b-ibm-s-small-reasoning-model-that-skips-the-family-s-agentic-training). Cal provar com respon en català. |
| 2 | Gemma 4 (Google) | [`gemma4:e2b`](https://ollama.com/library/gemma4), des de 4,6 GB; `gemma4:12b`, des de 7,7 GB | `google` | Apache 2.0. Accepta imatges. No té signatura que hàgim trobat. |
| 3 | Ministral 3 (Mistral AI, **França**) | [`ministral-3:3b`](https://ollama.com/library/ministral-3), 3 GB; `ministral-3:8b`, 6 GB | `mistralai` | Apache 2.0, del desembre de 2025: continua sent el petit més nou de Mistral. Accepta imatges. No l'hem provat. |
| 4 | Qwen3.5 (Alibaba) | [`qwen3.5:4b`](https://ollama.com/library/qwen3.5), des de 3,3 GB; `qwen3.5:9b`, des de 6,6 GB | `Qwen` | En local no envia dades al fabricant. No fer servir el seu servei web sense autorització. |
| 5 | Salamandra 7B (BSC) | No és a la biblioteca oficial, que sàpiguem | [`BSC-LT`](https://huggingface.co/BSC-LT/salamandra-7b-instruct-2606) | Model públic amb català. La fitxa no enllaça cap GGUF oficial d'aquesta versió: la conversió l'ha de fer el docent. |

Qui és cada fabricant i el seu web, a [Empreses i webs oficials](fabricants.md).

**Són els últims?** Comprovat el 31/12/2026, entre els que caben en un PC d'aula:

- **Granite 4.2** (agost de 2026), **Gemma 4** (2026) i **Qwen3.5** (2026) són l'última versió petita de cada família.
- **Qwen4** (desembre de 2026) només té una mida per baixar, 35B-A3B, però **hi cap en un PC amb 32 GB de RAM i 8 GB de gràfica**: vegeu a sota.
- **Salamandra 7B 2606** (juny de 2026) és [l'última](https://langtech-bsc.gitbook.io/aina-kit/models/models-de-text) de la seva família. La germana gran, ALIA-40b, sí que té GGUF oficial.
- Hem tret **Phi-4-mini**, de Microsoft: és de principis de 2025 i no n'hem trobat cap successor petit.

L'ordre valora la procedència, no la qualitat de les respostes. Aquesta la mesura el laboratori 1.

### Qwen4 35B-A3B en un PC de 32 GB amb 8 GB de gràfica

És un model gran, però per a cada paraula només en treballen uns 3.000 milions de paràmetres. La resta pot esperar a la RAM, i
una taula d'11,5 GB, al disc.

| | |
| --- | --- |
| **Equip** | [32 GB de RAM o més i 8 GB de gràfica](https://unsloth.ai/docs/get-started/fine-tuning-llms-guide/gguf-training), segons Unsloth, i un disc SSD |
| **Fitxer** | `UD-Q4_K_XL`, uns 36 GB: 24,7 que van a la RAM i a la gràfica, i 11,5 que es llegeixen del disc |
| **Provat** | En un Dell del departament amb 32 GB de RAM i 8 GB de gràfica: va bé. No n'hem mesurat la velocitat |
| **Velocitat publicada** | Amb 8 GB de gràfica, [uns 53 testimonis per segon](https://unsloth.ai/docs/models/qwen4) segons Unsloth, i [de 21 a 25](https://ollama.com/jetelain/Qwen4-35B-A3B) segons un usuari amb portàtil: depèn molt de l'equip |
| **Si va just** | Una versió de 3 bits, que demana [de 17 a 19 GB](https://unsloth.ai/docs/models/qwen4) sumant RAM i gràfica. Les d'1 i 2 bits de vegades es repeteixen |
| **Llicència** | Apache 2.0 |
| **Amb què** | Unsloth Desktop, que ho reparteix sol, o llama.cpp. Guia: [unsloth.ai](https://unsloth.ai/docs/models/qwen4) |

- És per a **una persona**: l'equip queda gairebé ple. Per a un servidor de grup o per als laboratoris, Granite 4.2 o Qwen3.5.
- El GGUF és d'[`unsloth`](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF), empresa coneguda, però **no del fabricant**. Comproveu que l'adreça comenci exactament així.
- Hi ha còpies *abliterated* que, a més, demanen un llama.cpp «modificat». No: és un programa d'un desconegut.
- Abans, poseu al dia Unsloth i llama.cpp: tots dos han tingut [fallades greus](fallades.md) en obrir models.

## On és el «checked» a cada catàleg

| Catàleg | Com es reconeix | Compte |
| --- | --- | --- |
| [Docker Hub](https://hub.docker.com/u/ai) | Espai `ai/`, amb la insígnia «Verified Publisher»: `ai/granite4.2`, `ai/gemma4`, `ai/qwen3.5` | L'editor verificat és Docker, no el fabricant del model |
| [Hugging Face](https://huggingface.co/blog/jeffboudier/soc2-iso27001-ai-compliance-guide) | Insígnia d'organització verificada al perfil del fabricant | Un «Verified» al costat d'un *commit* només diu qui l'ha signat. Les descàrregues i els «m'agrada» no proven res. |
| Ollama | Nom sense usuari: `granite4.2`. L'adreça és `ollama.com/library/...` | `usuari/granite4.2` és de la comunitat. Les etiquetes `cloud` no s'executen al PC. |
| LM Studio | Cercar l'organització del fabricant | `lmstudio-community` són [conversions de tercers](https://huggingface.co/lmstudio-community/Qwen3-8B-GGUF/blob/main/README.md), no fitxers oficials |
| llama.cpp i Jan | [`ggml-org`](https://huggingface.co/ggml-org/models), l'equip de llama.cpp | Conversions fiables per origen, però tampoc no són del fabricant |

## Comprovació abans de repartir un model

1. Copiar el nom des del web del fabricant, no des d'un cercador ni d'un vídeo.
2. Descartar els noms amb *uncensored* o *abliterated*: els [cinc models maliciosos de novembre](https://threatfrontier.com/articles/malspark-poisoned-gguf-models-windows-rat-file-tails-chat-templates) es presentaven com a «sense censura».
3. Preferir `safetensors` o GGUF. Mai `pickle` ni `trust_remote_code`.
4. Revisar la plantilla i apuntar l'identificador:

```bash
ollama pull granite4.2:3b
ollama show --template granite4.2:3b
ollama list    # apuntar l'ID al full de versions
```

5. El docent el baixa una vegada i el reparteix des d'un servidor del centre. Així tothom fa servir el mateix fitxer, com amb les *boxes* de Vagrant-Segur.

Ollama comprova que la descàrrega sigui íntegra, però no que el model sigui honest. La signatura d'IBM protegeix els fitxers del seu repositori, no la còpia d'Ollama. Verificar-la amb l'eina `model-signing` pot ser l'exercici de la lliçó 5; encara no s'ha provat.
