# Models oficials i com verificar-los

<p class="revisio" data-revisio="2026-12-24" data-dies="90">Última revisió: <strong>24/12/2026</strong>. Aquest contingut caduca: comproveu-lo a la font oficial. <a href="https://github.com/diegogonzalez48/IA-Segura/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    El primer model del curs és Granite 4.2 d'IBM: és petit, el fabricant en publica el fitxer GGUF i el repositori original porta signatura criptogràfica. Cap segell certifica que un model sigui segur: només diu **qui l'ha publicat**, com a Docker Hub.

## Models recomanats

| Ordre | Model i fabricant | Ordre a Ollama i mida | Repositori original | Per què i límit |
| --- | --- | --- | --- | --- |
| 1 | Granite 4.2 (IBM) | [`granite4.2:3b`](https://ollama.com/library/granite4.2), 2,2 GB; `granite4.2:8b`, 5,3 GB | [`ibm-granite`](https://huggingface.co/ibm-granite/granite-4.2-3b) | Apache 2.0. [Porta un fitxer de signatura `model.sig`](https://www.university-365.com/post/granite-4-2-3b-ibm-s-small-reasoning-model-that-skips-the-family-s-agentic-training). Cal provar com respon en català. |
| 2 | Gemma 4 (Google) | [`gemma4:e2b`](https://ollama.com/library/gemma4), des de 4,6 GB; `gemma4:12b`, des de 7,7 GB | `google` | Apache 2.0. Accepta imatges. No té signatura que hàgim trobat. |
| 3 | Phi-4-mini (Microsoft) | [`phi4-mini`](https://ollama.com/library/phi4-mini), 2,5 GB | `microsoft` | Alternativa per a 8 GB. No té signatura que hàgim trobat. |
| 4 | Qwen3.5 (Alibaba) | [`qwen3.5:4b`](https://ollama.com/library/qwen3.5), des de 3,3 GB; `qwen3.5:9b`, des de 6,6 GB | `Qwen` | En local no envia dades al fabricant. No fer servir el seu servei web sense autorització. |
| 5 | Salamandra 7B (BSC) | No és a la biblioteca oficial, que sàpiguem | [`BSC-LT`](https://huggingface.co/BSC-LT/salamandra-7b-instruct-2606) | Model públic amb català. La fitxa no enllaça cap GGUF oficial d'aquesta versió: la conversió l'ha de fer el docent. |

Qui és cada fabricant i el seu web, a [Empreses i webs oficials](fabricants.md).

L'ordre valora la procedència, no la qualitat de les respostes. Aquesta la mesura el laboratori 1.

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
