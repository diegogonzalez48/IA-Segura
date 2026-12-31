# Fallades greus i perills de cada eina

<p class="revisio" data-revisio="2026-12-31" data-dies="30">Última revisió: <strong>31/12/2026</strong>. Aquest contingut caduca: comproveu-lo a la font oficial. <a href="https://github.com/diegogonzalez48/IA-Segura/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    Cap eina de les comparatives principals té un historial net: totes han tingut fallades, incidents o avisos de seguretat. Per això el curs no ensenya quina és «la segura», sinó a actualitzar, aïllar i limitar qualsevol d'elles.

Llista consultada el 31/12/2026. Cada CVE enllaça al registre oficial del CVE Program. Recull els casos més greus trobats, no tots. Si una eina té poques fallades publicades, pot ser que ningú l'hagi auditada.

## Eines locals: versió mínima

| Eina | Fallades greus | Versió mínima | Perill que continua |
| --- | --- | --- | --- |
| Ollama | [CVE-2026-103663](https://www.cve.org/CVERecord?id=CVE-2026-103663), crítica: escriure fitxers sense autenticar-se. [CVE-2026-7482](https://www.cve.org/CVERecord?id=CVE-2026-7482): llegir la memòria del servidor. A Windows, [CVE-2026-42248](https://www.cve.org/CVERecord?id=CVE-2026-42248) i [42249](https://www.cve.org/CVERecord?id=CVE-2026-42249): actualitzacions sense comprovar la signatura. | 0.35.0; millor l'última (0.40.25 el 24/12/2026) | API sense autenticació. Les fonts no coincideixen sobre la versió que arregla l'actualitzador de Windows: baixar-la a mà del web oficial. |
| Jan | [Quatre CVE de 2025](https://www.securityweek.com/vulnerabilities-expose-jan-ai-systems-to-remote-manipulation/): una web podia escriure fitxers o donar ordres al servidor local. [CVE-2026-66005](https://www.cve.org/CVERecord?id=CVE-2026-66005): control d'origen defectuós. | 0.8.8 | No obrir el servidor a `0.0.0.0` |
| LM Studio | [CVE-2026-119979](https://www.cve.org/CVERecord?id=CVE-2026-119979): baixar un model podia instal·lar codi persistent. [CVE-2026-133994](https://www.zerodayinitiative.com/advisories/ZDI-26-1120/) i [133995](https://www.cve.org/CVERecord?id=CVE-2026-133995), crítiques: execució de codi. | 0.4.22+1 | Codi tancat: no es pot auditar. Testimonis d'API desactivats per defecte. |
| Open WebUI | [CVE-2026-154786](https://www.cve.org/CVERecord?id=CVE-2026-154786), crítica i publicada el 24/12/2026: una pàgina podia arribar al terminal. [CVE-2026-87995](https://www.cve.org/CVERecord?id=CVE-2026-87995): robatori de comptes. [CVE-2026-45672](https://www.cve.org/CVERecord?id=CVE-2026-45672): executar Python encara que estigués desactivat. | 0.13.5 | És una web amb comptes: cal TLS, registre tancat, i terminals i execució de codi apagats |
| AnythingLLM | [CVE-2026-48116](https://www.cve.org/CVERecord?id=CVE-2026-48116): executar ordres a través de l'agent. [CVE-2026-88055](https://www.cve.org/CVERecord?id=CVE-2026-88055): codi injectat a la web fins a la 1.16.1, sense correcció indicada quan es va publicar. | Posterior a la 1.16.1; millor l'última | L'agent pot llegir i escriure fitxers |
| llama.cpp | [CVE-2026-34159](https://www.cve.org/CVERecord?id=CVE-2026-34159), crítica: execució remota pel servei RPC. Diverses de [desembre de 2026](https://www.cve.org/CVERecord?id=CVE-2026-131833): un fitxer GGUF manipulat pot executar codi. | L'última; no hem pogut confirmar quina corregeix les de desembre | És el motor de molts altres programes, que hereten les fallades. No activar mai l'RPC. |
| Unsloth | [Studio](https://www.pillar.security/blog/look-dont-load-model-inspection-in-unsloth-studio-leads-to-critical-arbitrary-code-execution): triar un model n'executava el codi. [CVE-2026-93348](https://www.cve.org/CVERecord?id=CVE-2026-93348): injecció de codi en la configuració. | 2026.8.20, amb `unsloth-zoo` 2026.8.14 | Carrega models de tercers: només en una MV o un equip sense dades |
| GPT4All | [Avisos oberts sense resposta](https://github.com/nomic-ai/gpt4all/issues), com les baixades sense xifrar | Cap | [Sense versions noves](https://github.com/nomic-ai/gpt4all/releases) des del febrer de 2025: no instal·lar-lo |
| ComfyUI (imatge i vídeo) | [CVE-2026-68771](https://www.cve.org/CVERecord?id=CVE-2026-68771), crítica: executar codi sense autenticar-se. [CVE-2026-92816](https://www.cve.org/CVERecord?id=CVE-2026-92816): un flux de treball manipulat podia escriure fitxers fora de la carpeta. | 0.30.0; millor l'última | **Obrir el flux d'un desconegut és executar el seu codi.** Mai a la xarxa: només a `127.0.0.1` |
| ComfyUI-Manager i nodes de tercers | [Set avisos del 17/12/2026](https://github.com/Comfy-Org/ComfyUI-Manager/security/advisories), dos de crítics. [Easy-Use, CVE-2026-155917](https://www.cve.org/CVERecord?id=CVE-2026-155917): una fórmula executava codi. | Manager: millor l'última; [un dels crítics](https://github.com/Comfy-Org/ComfyUI-Manager/security/advisories/GHSA-9pfv-jgr6-c59p) s'arregla a la 3.43.2 i la 4.4.2 | Cada paquet de nodes és programa d'una altra persona: com menys, millor |
| whisper.cpp ([lab 6](labs/lab6-veu.md)) | [CVE-2026-150756](https://www.cve.org/CVERecord?id=CVE-2026-150756), mitjana: lectura fora de límits al servidor, fins a la 1.9.6. | L'última | El lab 6 no engega el servidor, només l'ordre `whisper-cli`. Models, només els oficials |
| Frigate (càmeres) | [CVE-2026-123007](https://github.com/blakeblackshear/frigate/security/advisories/GHSA-7822-v38f-8p44), crítica: control total sense contrasenya. | [0.18.3](https://github.com/blakeblackshear/frigate/releases/tag/v0.18.3); millor la 0.18.4 | Mai obert a Internet |

**El model també és un perill.** El desembre de 2026 es va publicar el cas d'[una còpia de Qwen4 35B-A3B «sense censura»](https://thehackernews.com/2026/12/threatsday-signal-tip-line-hijack.html) a Hugging Face, `AmbreAi/Qwen4-35B-A3B-Uncensored-GGUF`. La plantilla demana a un agent que baixi un programa per a Windows que roba contrasenyes i mina criptomoneda. Ho va trobar JFrog. GGUF i `safetensors` són més segurs que `pickle`, però no són una garantia. Abans de fer servir un model: autor conegut i revisió amb `ollama show --template NOM`.

## Serveis al núvol

Aquí les fallades les corregeix el proveïdor. L'alumne només pot controlar quines dades hi posa i quines aplicacions hi connecta.

| Eina | Incidents greus | Estat | Perill que continua |
| --- | --- | --- | --- |
| ChatGPT | [Xats compartits als cercadors](https://techcrunch.com/2025/07/31/your-public-chatgpt-queries-are-getting-indexed-by-google-and-other-search-engines/) (juliol de 2025). [Robatori de dades al proveïdor Mixpanel](https://openai.com/index/mixpanel-incident/) (novembre de 2025). [Canal ocult per treure xats i fitxers](https://research.checkpoint.com/2026/chatgpt-data-leakage-via-a-hidden-outbound-channel-in-the-code-execution-runtime/) (corregit el 20/2/2026). [Una instrucció amagada treia dades de Gmail](https://thehackernews.com/2026/09/chatgpt-flaw-let-planted-prompt-send.html) (setembre de 2026). | Els tres primers, tancats. Del quart, mireu l'article | Enllaços compartits i GPT personalitzats de desconeguts |
| Claude | [Claudy Day](https://www.oasis.security/blog/claude-ai-prompt-injection-data-exfiltration-vulnerability) (març de 2026): un enllaç podia treure l'historial de xats. Claude Code: un repositori maliciós executava codi ([CVE-2025-59536](https://www.cve.org/CVERecord?id=CVE-2025-59536)) o robava la clau d'API ([CVE-2026-21852](https://www.cve.org/CVERecord?id=CVE-2026-21852)). [Codi font publicat per error](https://thehackernews.com/2026/04/claude-code-tleaked-via-npm-packaging.html) (març de 2026). | Injecció de Claudy Day corregida; de la resta de la cadena, no hem trobat confirmació. CVE corregides a la 2.0.65. | [Continuen sortint atacs](https://www.securityweek.com/topics/prompt-injection/) amb repositoris que semblen normals. No obrir repositoris desconeguts. |
| Gemini | [GeminiJack](https://noma.security/noma-labs/geminijack) (desembre de 2025, versió d'empresa) i [invitacions de calendari](https://thehackernews.com/2026/01/google-gemini-prompt-injection-flaw.html) (gener de 2026): text amagat que treia dades privades. | Corregits | Connexió amb Gmail, Drive i Calendar |
| Gemini Notebook (abans NotebookLM) | [Documents amb instruccions amagades](https://embracethered.com/blog/posts/2024/google-notebook-ml-data-exfiltration/) que podien treure dades (2024) | Corregit el 2024. | Fonts pujades sense revisar |
| Microsoft 365 Copilot | EchoLeak, [CVE-2025-32711](https://www.cve.org/CVERecord?id=CVE-2025-32711), crítica: un correu treia dades sense cap clic. [Resums de correus confidencials](https://www.bleepingcomputer.com/news/microsoft/microsoft-says-bug-causes-copilot-to-summarize-confidential-emails/) saltant-se les polítiques (gener de 2026). | EchoLeak, corregit. L'altre, amb correcció desplegada des de febrer de 2026. | Veu tot el que pot veure el compte |
| GitHub Copilot | [CVE-2025-53773](https://embracethered.com/blog/posts/2025/github-copilot-remote-code-execution-via-prompt-injection/): execució de codi. [CamoLeak](https://www.theregister.com/2025/10/09/github_copilot_chat_vulnerability/), 9,6: robatori de codi i secrets de repositoris privats. | Corregits l'agost de 2025 | Comentaris i incidències de tercers |
| Mistral Vibe | [Atac a la cadena de subministrament](https://docs.mistral.ai/resources/release-notes/mai-2026-002-tanstack-supply-chain-attack-mistral-sdk) (maig de 2026): paquets de programació contaminats durant unes tres hores. [CVE-2026-122134](https://www.cve.org/CVERecord?id=CVE-2026-122134) i [122135](https://www.cve.org/CVERecord?id=CVE-2026-122135): un repositori executava ordres. | CVE corregides a la 3.0.3. Mistral publica els seus [avisos de seguretat](https://docs.mistral.ai/resources/security-advisories). | L'eina de programació amb repositoris desconeguts |
| DeepSeek | [Base de dades oberta](https://www.wiz.io/blog/wiz-research-uncovers-exposed-deepseek-database-leak) amb més d'un milió de línies: xats i claus (gener de 2025). [Bloqueig a Itàlia](https://www.garanteprivacy.it/home/docweb/-/docweb-display/docweb/10097450). | Base de dades tancada | L'autoritat italiana va trobar insuficients les explicacions de l'empresa: no fer-lo servir |
| Lumo | Cap en fonts de confiança. Això **no vol dir** que no n'hi hagi | — | No n'hem trobat cap auditoria independent. El servidor desxifra la pregunta per respondre-la. |

## Eines de prova i agents

| Eina | Fallades trobades | Perill que continua |
| --- | --- | --- |
| garak i promptfoo | Cap de greu en la cerca feta | Generen atacs reals: només contra el servidor propi i dins de l'abast signat |
| Presidio | Cap de greu en la cerca feta | Pot deixar dades sense detectar: cal revisar el resultat a mà |
| Salamandra i ALIA | Cap de greu en la cerca feta | Els mateixos que qualsevol model: respostes falses i còpies no oficials |
| Cline | [Paquet npm 2.3.0 contaminat](https://www.f5.com/labs/articles/weekly-threat-bulletin-february-25th-2026) (17/2/2026), publicat amb un testimoni robat. Corregit a la 2.4.0. | És un agent: només demostració del docent |
| OpenCode | [CVE-2026-22812](https://www.cve.org/CVERecord?id=CVE-2026-22812): una web podia executar ordres. [CVE-2026-22813](https://www.cve.org/CVERecord?id=CVE-2026-22813), crítica. Corregides a la 1.1.10. | És un agent: només demostració del docent |

## Què tenen en comú

1. **Text que dona ordres.** Un correu, un PDF o una incidència amaguen instruccions. Solució parcial: no connectar comptes reals ni permetre accions.
2. **Models i repositoris que executen codi.** Es tracten com un executable desconegut.
3. **Serveis locals sense clau.** «Només és a localhost» no protegeix d'una web maliciosa oberta al navegador.
4. **La cadena de subministrament.** Es fixa la versió, es verifica l'origen i no s'instal·la res el mateix dia que surt, tret de les correccions de seguretat.

**Regla del curs:** cada mes i abans de cada laboratori, el docent revisa aquesta taula i actualitza la imatge de la MV. Una eina per sota de la versió mínima no s'engega a classe.
