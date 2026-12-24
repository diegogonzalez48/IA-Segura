# Bibliografia, webgrafia i videografia

<p class="revisio" data-revisio="2026-12-24" data-dies="180">Última revisió: <strong>24/12/2026</strong>. Aquest contingut caduca: comproveu-lo a la font oficial. <a href="https://github.com/diegogonzalez48/IA-Segura/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    Si només en mires tres: el vídeo de 3Blue1Brown per entendre què és un model, la llista d'OWASP per saber com s'ataca i les
    orientacions del Departament per saber què es pot fer a classe. La resta és per aprofundir.

!!! note "Com s'ha fet la tria"
    S'han comprovat l'existència, l'autoria i l'enllaç. **No** s'han llegit tots els llibres ni s'han vist tots els vídeos
    sencers: el docent ha de mirar-los abans de posar-los a classe. Cap no és obligatori ni cal comprar res. Les fonts de
    cada comparativa són a la seva taula.

## Videografia

| Vídeo | Idioma | Durada | Per a |
| --- | --- | --- | --- |
| [Large Language Models explained briefly](https://www.3blue1brown.com/lessons/mini-llm), de 3Blue1Brown | Anglès | 8 min | [L0](l00-que-es.md): obrir la primera sessió |
| [IA: la nova evolució](https://www.3cat.cat/3cat/intelligencia-artificial-i-ara-que-ens-espera/noticia/3251053/), «30 minuts» de 3Cat (2023) | Català | 44 min | L0 i 1665: impacte en diversos sectors |
| [La IA i la ment humana](https://www.3cat.cat/3cat/podra-la-intelligencia-artificial-arribar-a-equiparar-se-a-la-ment-humana/noticia/3320775/), «30 minuts» de 3Cat | Català | 30 min | L0: debat sobre què entén i què no |
| [Col·lecció de documentals sobre IA](https://www.3cat.cat/3cat/coleccio/25130/), de 3Cat | Català | 30–50 min | L0 i L12. N'hi ha sobre la relació afectiva amb els xats: convé preparar-lo amb la tutoria |
| [AI Red Teaming 101](https://learn.microsoft.com/en-us/security/ai-red-team/training), de Microsoft | Anglès | Capítols curts | [L10](l10-atacs.md) i C038 |
| [Deep Dive into LLMs like ChatGPT](https://www.youtube.com/watch?v=7xTGNNLPyMI), d'Andrej Karpathy (2025) | Anglès | 3 h 30 min | Docents i alumnat que en vulgui més |

!!! tip "Fer servir un vídeo a classe"
    Millor deu minuts amb una pregunta concreta que un documental sencer. Una que funciona sempre: «quina afirmació del vídeo
    comprovaries, i on?».

## Pràctica en línia

| Lloc | Què és | Compte |
| --- | --- | --- |
| [Web LLM attacks](https://portswigger.net/web-security/llm-attacks), de PortSwigger | Laboratoris gratuïts d'atacs a xats integrats en webs | Cal registrar-se. Nivell C038 |
| [Gandalf](https://gandalf.lakera.ai/), de Lakera | Joc: fer que un model reveli una contrasenya, per nivells | El que hi escrius ho rep una empresa: només text inventat |
| [AI Red Teaming Playground Labs](https://github.com/microsoft/AI-Red-Teaming-Playground-Labs), de Microsoft | Dotze reptes per muntar al teu equip | Necessita un servei de model de pagament: demostració del docent |

Cap alumne no està obligat a crear-hi un compte. El [laboratori 5](labs/lab5-document.md) cobreix el mateix en local.

## Llibres

| Llibre | Nivell | Per a què |
| --- | --- | --- |
| Ramon López de Mántaras, *100 coses que cal saber sobre intel·ligència artificial*. Cossetània, 2023. ISBN 978-84-1356-140-0 (digital) | Inicial, **en català** | Entendre la IA sense exageracions. Bon candidat per a la biblioteca del centre |
| Steve Wilson, *The Developer's Playbook for Large Language Model Security*. O'Reilly, 2024. ISBN 978-1-0981-6220-7 | Mitjà | L10 i L11. L'autor és el fundador de la llista d'OWASP |
| Jay Alammar i Maarten Grootendorst, *Hands-On Large Language Models*. O'Reilly, 2024. ISBN 978-1-0981-5096-9 | Mitjà | L0, L5 i L9, molt visual |
| Chip Huyen, *AI Engineering*. O'Reilly, 2025 | Avançat | L2: avaluar i triar models |
| Sebastian Raschka, *Build a Large Language Model (From Scratch)*. Manning, 2024. ISBN 978-1-63343-716-6 | Avançat | Construir-ne un de petit amb Python |

Els llibres tècnics són en anglès. Els conceptes duren; les ordres i els noms de productes, menys: contrasteu-los.

## Webgrafia: seguretat

- OWASP: [Top 10 per a aplicacions amb LLM 2026](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/) i
  [full de seguretat per a MCP](https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet)
- NIST: [taxonomia d'atacs a sistemes d'IA](https://csrc.nist.gov/pubs/ai/100/2/e2025/final) (AI 100-2, 2025). N'hi ha un esborrany nou de 2026
- MITRE: [ATLAS](https://atlas.mitre.org/), tàctiques i tècniques contra la IA, amb el format d'ATT&CK
- INCIBE-CERT: [mesures davant dels models d'IA de frontera](https://www.incibe.es/incibe-cert/blog/medidas-de-ciberseguridad-y-ciberresiliencia-ante-modelos-de-ia-de-frontera) (2026)
- INCIBE: [frau amb veu clonada](https://www.incibe.es/linea-de-ayuda-en-ciberseguridad/casos-reales/nuevo-metodo-de-fraude-usando-la-voz-de-un-familiar-creada-con-inteligencia-artificial)
- MCP: [bones pràctiques de seguretat](https://modelcontextprotocol.io/docs/tutorials/security/security_best_practices)
- NVIDIA: [garak](https://github.com/NVIDIA/garak), escàner de vulnerabilitats de models

## Webgrafia: normativa i educació

- [Orientacions per a l'ús de la IA als centres educatius](https://repositori.educacio.gencat.cat/handle/20.500.12694/8382) (Departament, 2026)
- [El Treball de Recerca en temps d'IA](https://repositori.educacio.gencat.cat/handle/20.500.12694/8043) (Departament, 2026)
- [Pàgina d'IA d'XTEC](https://projectes.xtec.cat/ia/)
- [La inteligencia artificial en la formación profesional](https://www.iiia.csic.es/media/filer_public/51/01/51014b6c-5804-4ec6-9d18-44e536d5b3cb/aea_informe-inteligencia-artificial-fp_esp_final_compressed.pdf) (IIIA-CSIC i Ayuda en Acción, 2025)
- AEPD: [política d'ús d'IA generativa](https://www.aepd.es/documento/politica-iag-aepd.pdf) i el seu
  [resum](https://www.aepd.es/guias/sumario-recomendaciones-iag-aepd.pdf). Un model real per a la política de la [L12](l12-ofensiva.md)
- [Reglament europeu d'IA](https://eur-lex.europa.eu/eli/reg/2024/1689/oj). Compte: el 2026 s'ha modificat; mireu-ne la versió consolidada

## Webgrafia: documentació tècnica

- Ollama: [preguntes freqüents](https://docs.ollama.com/faq), [instal·lació a Linux](https://docs.ollama.com/linux) i
  [API de xat](https://docs.ollama.com/api/chat)
- Open WebUI: [bastionatge](https://docs.openwebui.com/getting-started/advanced-topics/hardening) i
  [variables d'entorn](https://docs.openwebui.com/reference/env-configuration)
- Hugging Face: [cursos oberts](https://huggingface.co/learn)
- IBM: [verificar la signatura de Granite](https://www.ibm.com/granite/docs/model-standards/signature-verification)
- Sigstore: [model-transparency](https://github.com/sigstore/model-transparency)
- Softcatalà: [IA al teu ordinador](https://www.softcatala.org/ia-local/)

## Altres guies del mateix autor

- [Bash segur](https://diegogonzalez48.github.io/Bash-Segur/) i [Docker CE segur](https://diegogonzalez48.github.io/Docker-CE-Segur/)
