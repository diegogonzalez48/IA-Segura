# Fallades greus i perills de cada eina

<p class="revisio" data-revisio="2026-12-24" data-dies="30">Última revisió: <strong>24/12/2026</strong>. Aquest contingut caduca: comproveu-lo a la font oficial. <a href="https://github.com/diegogonzalez48/IA-Segura/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    Cap eina de les comparatives principals té un historial net: totes han tingut fallades, incidents o avisos de seguretat. Per això el curs no ensenya quina és «la segura», sinó a actualitzar, aïllar i limitar qualsevol d'elles.

Llista consultada el 24/12/2026. Recull els casos més greus trobats, no tots. Si una eina té poques fallades publicades, pot ser que ningú l'hagi auditada.

## Eines locals: versió mínima

| Eina | Fallades greus | Versió mínima | Perill que continua |
| --- | --- | --- | --- |
| Ollama | [CVE-2026-103663](https://walterstein.eu/en/security-alerts/ollama-cve-2026-103663), crítica: escriure fitxers sense autenticar-se. [CVE-2026-7482](https://labs.cloudsecurityalliance.org/research/csa-research-note-exposed-ollama-third-party-occupation-2026/): llegir la memòria del servidor. A Windows, [CVE-2026-42248 i 42249](https://threatfrontier.com/articles/ollama-windows-cve-2026-42249-metasploit-persistence-module): actualitzacions sense comprovar la signatura. | 0.35.0; millor l'última (0.40.25 el 24/12/2026) | API sense autenticació. Les fonts no coincideixen sobre la versió que arregla l'actualitzador de Windows: baixar-la a mà del web oficial. |
| Jan | [Quatre CVE de 2025](https://www.securityweek.com/vulnerabilities-expose-jan-ai-systems-to-remote-manipulation/): una web podia escriure fitxers o donar ordres al servidor local. [CVE-2026-66005](https://app.opencve.io/cve/CVE-2026-66005): control d'origen defectuós. | 0.8.8 | No obrir el servidor a `0.0.0.0` |
| LM Studio | [CVE-2026-119979](https://www.vanta.com/resources/download-a-model-install-a-backdoor-persistent-code-execution-in-lm-studio): baixar un model podia instal·lar codi persistent. [CVE-2026-133994](https://www.zerodayinitiative.com/advisories/ZDI-26-1120/) i [133995](https://walterstein.eu/en/security-alerts/lm-studio-cve-2026-133995), crítiques: execució de codi. | 0.4.22+1 | Codi tancat: no es pot auditar. Testimonis d'API desactivats per defecte. |
| Open WebUI | [CVE-2026-154786](https://cvefeed.io/vuln/detail/CVE-2026-154786), crítica i publicada el 24/12/2026: una pàgina podia arribar al terminal. [CVE-2026-87995](https://exploit-intel.com/vuln/CVE-2026-87995): robatori de comptes. [CVE-2026-45672](https://www.sentinelone.com/vulnerability-database/cve-2026-45672/): executar Python encara que estigués desactivat. | 0.13.5 | És una web amb comptes: cal TLS, registre tancat, i terminals i execució de codi apagats |
| AnythingLLM | [CVE-2026-48116](https://cvefeed.io/vuln/detail/CVE-2026-48116): executar ordres a través de l'agent. [CVE-2026-88055](https://vuldb.com/cve/CVE-2026-88055): codi injectat a la web fins a la 1.16.1, sense correcció indicada quan es va publicar. | Posterior a la 1.16.1; millor l'última | L'agent pot llegir i escriure fitxers |
| llama.cpp | [CVE-2026-34159](https://particula.tech/blog/llama-cpp-server-security-hardening-rpc-port), crítica: execució remota pel servei RPC. Diverses de [desembre de 2026](https://www.cve.org/CVERecord?id=CVE-2026-131833): un fitxer GGUF manipulat pot executar codi. | L'última; no hem pogut confirmar quina corregeix les de desembre | És el motor de molts altres programes, que hereten les fallades. No activar mai l'RPC. |
| Unsloth | [Studio](https://www.pillar.security/blog/look-dont-load-model-inspection-in-unsloth-studio-leads-to-critical-arbitrary-code-execution): triar un model n'executava el codi. [CVE-2026-93348](https://labs.cloudsecurityalliance.org/research/csa-research-note-unsloth-config-code-injection-20261030-csa/): injecció de codi en la configuració. | 2026.8.20, amb `unsloth-zoo` 2026.8.14 | Carrega models de tercers: només en una MV o un equip sense dades |
| GPT4All | [Avisos oberts sense resposta](https://github.com/nomic-ai/gpt4all/issues), com les baixades sense xifrar | Cap | [Sense manteniment](https://www.promptquorum.com/power-local-llm/gpt4all-review) des de maig de 2025: no instal·lar-lo |

**El model també és un perill.** El novembre de 2026 es van trobar [cinc models GGUF maliciosos](https://www.betterclaw.io/blog/is-ollama-safe) a Hugging Face, amb instruccions amagades a la plantilla. GGUF i `safetensors` són més segurs que `pickle`, però no són una garantia. Abans de fer servir un model: autor conegut i revisió amb `ollama show --template NOM`.

## Serveis al núvol

Aquí les fallades les corregeix el proveïdor. L'alumne només pot controlar quines dades hi posa i quines aplicacions hi connecta.

| Eina | Incidents greus | Estat | Perill que continua |
| --- | --- | --- | --- |
| ChatGPT | [Xats compartits als cercadors](https://www.orionsec.io/blog/chatgpt-data-leaks) (juliol de 2025). Robatori de noms i correus al proveïdor Mixpanel (novembre de 2025). Canal ocult per treure xats i fitxers (corregit el febrer de 2026). 53 casos d'imatges d'usuaris publicades per agents de recerca (setembre de 2026). | Tancats, segons OpenAI | Enllaços compartits i GPT personalitzats de desconeguts |
| Claude | [Claudy Day](https://www.oasis.security/blog/claude-ai-prompt-injection-data-exfiltration-vulnerability) (març de 2026): un enllaç podia treure l'historial de xats. [Claude Code](https://ccleaks.com/news/claude-code-cve-rce-credential-theft): un repositori maliciós executava codi (CVE-2025-59536) o robava la clau d'API (CVE-2026-21852). [Codi font publicat per error](https://www.akto.io/blog/claude-code-vulnerabilities) (març de 2026). | Injecció de Claudy Day corregida; de la resta de la cadena, no hem trobat confirmació. CVE corregides a la 2.0.65. | [Adversa](https://adversa.ai/blog/claude-code-vulnerabilities/) descriu altres tècniques contra Claude Code que Anthropic no considera fallades. No obrir repositoris desconeguts. |
| Gemini | [GeminiJack](https://digitalsafetysquad.com/ai_safety/is-google-gemini-safe/) (desembre de 2025, versió d'empresa) i [invitacions de calendari](https://thehackernews.com/2026/01/google-gemini-prompt-injection-flaw.html) (gener de 2026): text amagat que treia dades privades. | Corregits | Connexió amb Gmail, Drive i Calendar |
| Gemini Notebook (abans NotebookLM) | [Documents amb instruccions amagades](https://embracethered.com/blog/posts/2024/google-notebook-ml-data-exfiltration/) que podien treure dades (2024) | Corregit el 2024. Un [informe de 2026](https://kenhuangus.substack.com/p/indirect-prompt-injection-with-cross) en descriu de nous; no l'hem pogut contrastar. | Fonts pujades sense revisar |
| Microsoft 365 Copilot | [EchoLeak](https://socprime.com/blog/cve-2025-32711-zero-click-ai-vulnerability/), CVE-2025-32711, crítica: un correu treia dades sense cap clic. [Resums de correus confidencials](https://www.bleepingcomputer.com/news/microsoft/microsoft-says-bug-causes-copilot-to-summarize-confidential-emails/) saltant-se les polítiques (gener de 2026). | EchoLeak, corregit. L'altre, amb correcció desplegada des de febrer de 2026. | Veu tot el que pot veure el compte |
| GitHub Copilot | [CVE-2025-53773](https://embracethered.com/blog/posts/2025/github-copilot-remote-code-execution-via-prompt-injection/): execució de codi. [CamoLeak](https://air.enkryptai.com/i/AIR-2025-0145/), 9,6: robatori de codi i secrets de repositoris privats. | Corregits l'agost de 2025 | Comentaris i incidències de tercers |
| Mistral Vibe | [Atac a la cadena de subministrament](https://www.safestate.com/post/hackers-put-mistral-ai-source-code-up-for-sale-after-supply-chain-attack) (maig de 2026): paquets contaminats i codi robat. [CVE-2026-122134](https://vulners.com/cve/CVE-2026-122134) i [122135](https://vulners.com/euvd/EUVD-2026-117089): un repositori executava ordres. | CVE corregides a la 3.0.3. No consta que s'hi exposessin xats. | L'eina de programació amb repositoris desconeguts |
| DeepSeek | [Base de dades oberta](https://www.techtarget.com/searchsecurity/news/366618594/Wiz-reveals-DeepSeek-database-exposed-API-keys-chat-histories) amb més d'un milió de línies: xats i claus (gener de 2025). [Bloqueig a Itàlia](https://futureskills.academy/lab/incidents/deepseek-clickhouse-exposure-2025/). | Base de dades tancada | [Dades en servidors de la Xina](https://beesensible.eu/resources/blog/deepseek-privacy-risks/): no fer-lo servir |
| Lumo | Una [prova de 2025](https://evren.ninja/lumo-ai-vulnerability.html) va treure dades amb un PDF manipulat | No hem trobat resposta del fabricant | [Sense auditoria independent coneguda](https://baizaar.tools/proton-lumo-review-2026/). El servidor desxifra la pregunta per respondre-la. |

## Eines de prova i agents

| Eina | Fallades trobades | Perill que continua |
| --- | --- | --- |
| garak i promptfoo | Cap de greu en la cerca feta | Generen atacs reals: només contra el servidor propi i dins de l'abast signat |
| Presidio | Cap de greu en la cerca feta | Pot deixar dades sense detectar: cal revisar el resultat a mà |
| Salamandra i ALIA | Cap de greu en la cerca feta | Els mateixos que qualsevol model: respostes falses i còpies no oficials |
| Cline | [Paquet npm 2.3.0 contaminat](https://www.f5.com/labs/articles/weekly-threat-bulletin-february-25th-2026) (17/2/2026), publicat amb un testimoni robat. Corregit a la 2.4.0. | És un agent: només demostració del docent |
| OpenCode | [CVE-2026-22812](https://cvefeed.io/vuln/detail/CVE-2026-22812): una web podia executar ordres. [CVE-2026-22813](https://cvedato.com/cve/CVE-2026-22813), crítica. Corregides a la 1.1.10. | És un agent: només demostració del docent |

## Què tenen en comú

1. **Text que dona ordres.** Un correu, un PDF o una incidència amaguen instruccions. Solució parcial: no connectar comptes reals ni permetre accions.
2. **Models i repositoris que executen codi.** Es tracten com un executable desconegut.
3. **Serveis locals sense clau.** «Només és a localhost» no protegeix d'una web maliciosa oberta al navegador.
4. **La cadena de subministrament.** Es fixa la versió, es verifica l'origen i no s'instal·la res el mateix dia que surt, tret de les correccions de seguretat.

**Regla del curs:** cada mes i abans de cada laboratori, el docent revisa aquesta taula i actualitza la imatge de la MV. Una eina per sota de la versió mínima no s'engega a classe.
