# Rànquings i campionats de models

<p class="revisio" data-revisio="2026-12-25" data-dies="30">Última revisió: <strong>25/12/2026</strong>. Aquest contingut caduca: comproveu-lo a la font oficial. <a href="https://github.com/diegogonzalez48/IA-Segura/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    **No hi ha cap campionat mundial oficial d'IA.** Hi ha webs serioses que mesuren coses diferents, i per això cada una té
    un «campió» diferent. Per a un model que hagi de cabre al teu equip, comença per
    [Artificial Analysis, models petits](https://artificialanalysis.ai/models/open-source/small).

!!! warning "Un campió caduca en setmanes"
    Aquesta pàgina ensenya **on mirar**. Els noms i les xifres són una foto del **25/12/2026**: val el que digui el web original.

## Quina web miro?

| Vull saber… | Web | Què mesura |
| --- | --- | --- |
| Quin model **local** és més capaç | Artificial Analysis: [fins a 4B](https://artificialanalysis.ai/models/open-source/tiny) i [de 4B a 40B](https://artificialanalysis.ai/models/open-source/small) | Moltes proves resumides en un índex |
| Quines respostes **agraden més** | [Arena](https://arena.ai/leaderboard/text) (abans LMArena i Chatbot Arena) | Vots de persones entre dues respostes anònimes. Mesura preferència, **no si és veritat** |
| El mateix, amb una web **pública europea** | [compar:IA](https://arene.comparia.beta.gouv.fr/ranking) | Vots a cegues, sobretot en francès. Hi posa la mida, l'energia i el tipus de llicència de cada model |
| Com evoluciona tot plegat | [Epoch AI](https://epoch.ai/benchmarks) | Proves pròpies i externes, amb històric |
| Com de **ràpid** va la IA al meu equip | [MLPerf Client](https://mlcommons.org/benchmarks/client/) | Velocitat, **no intel·ligència**. És un programa que s'instal·la |

!!! info "I en català?"
    No en recomanem cap. El 25/12/2026, CLUB (projecte AINA, del BSC) no acceptava la connexió i La Leaderboard (SomosNLP)
    sortia amb error a l'última còpia consultada, del novembre. El català es prova a classe, amb el
    [laboratori 1](labs/lab1-comparativa.md).

## Qui hi ha al darrere i de quin país

Cap no és un organisme oficial que reparteixi títols. Són entitats identificades, i de cadascuna cal saber **qui la paga**.

| Web | Qui la fa | País | Qui la paga i què cal vigilar |
| --- | --- | --- | --- |
| Artificial Analysis | [Artificial Analysis, Inc.](https://artificialanalysis.ai/about), empresa privada | Estats Units | Subscripcions i proves privades per a empreses d'IA. Diu que ningú no paga per sortir als rànquings públics |
| Arena | Arena Intelligence Inc., empresa privada nascuda a la Universitat de Berkeley | Estats Units | Inversors privats. Ven avaluacions als mateixos fabricants que classifica |
| compar:IA | [Ministeri de Cultura](https://www.data.gouv.fr/datasets/compar-ia), **govern** | **França** | Diners públics. Publica les converses i els vots com a dades obertes |
| Epoch AI | [Epoch AI](https://epoch.ai/about/transparency), entitat sense ànim de lucre | Estats Units | Donacions. El 2024 va tardar a dir que OpenAI havia pagat una de les seves proves, FrontierMath |
| MLPerf | [MLCommons](https://mlcommons.org/about-us/), consorci sense ànim de lucre | Estats Units | Empreses i universitats. Hi ha fabricants que també s'hi mesuren, com NVIDIA, Intel i Google |
| ARC Prize | [ARC Prize Foundation](https://arcprize.org/policy), entitat sense ànim de lucre | Estats Units | Donacions, també de laboratoris d'IA |
| Kaggle Game Arena | Kaggle, de Google | Estats Units | Google, que també hi competeix |

### Què publiquen les grans empreses i els governs?

| Qui | Què hi ha | Compara models? |
| --- | --- | --- |
| **Google** (Estats Units) | [Kaggle Benchmarks](https://www.kaggle.com/benchmarks), amb proves pròpies com [FACTS](https://www.kaggle.com/benchmarks/google/facts), que mesura si les respostes són certes | **Sí**, també els de la competència. Google hi participa i sovint hi surt primer |
| **Microsoft** (Estats Units) | [Classificacions de Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/model-benchmarks): qualitat, seguretat, cost i velocitat. En versió preliminar | **Sí**, però els del seu catàleg, que és el que ven |
| **NVIDIA** (Estats Units) | [Pàgina de rendiment](https://www.nvidia.com/en-us/data-center/dgx-cloud-benchmarking/) | No: velocitat del seu maquinari |
| **Intel** (Estats Units) | [Models a l'AI PC amb OpenVINO](https://docs.openvino.ai/2025/about-openvino/performance-benchmarks/generative-ai-performance.html), dades de setembre de 2025 | No: velocitat i memòria en equips Intel |
| **AMD** (Estats Units) | [Resultats amb ROCm](https://www.amd.com/en/developer/resources/rocm-hub/ai-cloud-development/performance-results.html) | No: velocitat de les seves targetes de servidor |
| **Govern dels Estats Units** (NIST, CAISI) | Informes solts, com el de [DeepSeek V4 Pro](https://www.nist.gov/news-events/news/2026/05/caisi-evaluation-deepseek-v4-pro) | Un model cada vegada, sense rànquing |
| **Govern del Regne Unit** (AI Security Institute) | [Inspect](https://inspect.aisi.org.uk/evals/), proves per executar un mateix | No és un rànquing |

!!! tip "Qui fabrica no és neutral"
    El domini d'una gran empresa és estable, però la comparativa la fa una part interessada. Per comparar NVIDIA, Intel i AMD
    entre ells, millor MLPerf: tots segueixen les mateixes regles.

### Quines duraran?

Ningú no ho pot garantir. Un domini que caduca el pot comprar qualsevol i omplir-lo de programari maliciós o anuncis.

| Estabilitat | Web | Per què |
| --- | --- | --- |
| **Més alta** | compar:IA, MLPerf, Kaggle | Un domini de govern (`gouv.fr`), un consorci amb moltes empreses, i Google |
| **Mitjana** | Epoch AI, ARC Prize | Viuen de donacions |
| **Més baixa** | Artificial Analysis, Arena | Empreses joves. Arena ja ha canviat dues vegades de nom i de domini |

- **Exemple real:** l'AIMO Prize va tancar el setembre de 2026. Per això aquí l'enllaç va a Kaggle i no al seu domini.
- **Què fem nosaltres:** cada setmana, un programa mira si els dominis d'aquesta pàgina i de la d'[empreses](fabricants.md)
  s'han tornat a registrar o porten a un altre lloc
  ([resultats](https://github.com/diegogonzalez48/IA-Segura/actions/workflows/dominis.yml)). No detecta un web atacat que
  conserva el domini, i alguns registres no es poden consultar.
- **Què fas tu:** si et demana baixar un programa, acceptar notificacions, copiar una ordre o posar una targeta, tanca-la i avisa.

!!! danger "🔒 Mirar sí, escriure-hi no"
    - Per consultar aquests rànquings **no cal** compte, ni instal·lar res, ni donar dades.
    - **compar:IA també és un xat**, i les preguntes i respostes es publiquen. Només la classificació.
    - **Arena també és un xat.** Avisa que les converses es passen als proveïdors d'IA i es poden fer públiques
      ([política de privacitat](https://help.arena.ai/articles/3765052346-privacy-policy)). A classe, només la classificació.
    - Hem comprovat qui és el responsable i quin és el domini. **No és una auditoria de seguretat** de cada web.

## Els primers, entre els que es poden executar en local

Índex de progrés d'Artificial Analysis. Només es comparen dins de la mateixa mida.

| Lloc | Fins a 4B (portàtil normal) | De 4B a 40B (cal bona gràfica o molta memòria) |
| --- | --- | --- |
| 1 | Nanbeige4.3-3B · 281 | Muse Glimmer 1.5, 30B (Meta) · 323 |
| 2 | K2 Horizon 3.7B (Institute of Foundation Models) · 239 | Qwen4 35B A3B (Alibaba) · 305 |
| 3 | LFM3-1.7B (Liquid AI) · 230 | Inkling 2 Mini, 26B (Thinking Machines) · 299 |
| 4 | MiniCPM5-2B (OpenBMB) · 221 | Nanbeige4.3-33B · 299 |
| 5 | Granite 4.2 3B (IBM) · 197 | K2 Horizon MoVA 36B · 275 |

De cada model hi ha la millor configuració. **Granite 4.2 3B** és un dels models dels nostres laboratoris.

!!! danger "🔒 Ser el primer no vol dir ser segur"
    El rànquing no mira qui publica el fitxer, la llicència ni si obeeix instruccions amagades. Abans de baixar un campió,
    comproveu que surt del compte oficial del fabricant: [Models oficials](models.md) i [lliçó L5](l05-models.md).

    Els grans models oberts que encapçalen les llistes generals tampoc no caben en un ordinador d'aula, encara que
    es puguin baixar.

## Campionats de veritat

Competicions amb regles, participants i guanyador. Cap no és un «mundial» reconegut.

| Competició | Què s'hi fa | Últim resultat |
| --- | --- | --- |
| [ARC Prize](https://arcprize.org/competitions/2026) | Trencaclosques nous que no es poden memoritzar | 2026: Yi-Chia Chen @ Fields Model a ARC-AGI-2 (91,3 %) i Tufa Labs a ARC-AGI-3 (72,6 %). La propera edició s'anuncia per al primer trimestre de 2027 |
| [AIMO 3](https://www.kaggle.com/competitions/ai-mathematical-olympiad-progress-prize-3) (premi **tancat** el setembre de 2026) | Problemes d'olimpíada matemàtica, a Kaggle | Juny de 2026: equip Exalted Joseph, amb el model obert gpt-oss-120b |
| [Kaggle Game Arena](https://www.kaggle.com/game-arena) | Models que juguen entre ells a escacs, pòquer i *Werewolf* | Classificació contínua. L'impulsa Google, que també hi competeix |
| [MLPerf Inference](https://mlcommons.org/benchmarks/inference-datacenter/) | Velocitat de servidors, no de models | Ronda v6.1, setembre de 2026 |

## Quins ja no serveixen

Surten molt als cercadors, però les dades són antigues:

- **Open LLM Leaderboard**, de Hugging Face: [tancat el març de 2025](https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard/discussions/1135).
- **SWE-bench Verified**: Epoch AI el dona per [contaminat](https://epoch.ai/benchmarks/swe-bench-verified/review), perquè els models han vist el codi de les proves.
- **Aider** i **LiveCodeBench**: sense actualitzar des de 2025.

## Com es fan trampes

- **Triar el millor intent.** Un [estudi de 2025](https://arxiv.org/abs/2504.20879) va trobar 27 variants privades de Meta provades a Chatbot Arena abans de publicar Llama 4.
- **Haver vist l'examen.** Si les preguntes són públiques, poden acabar a l'entrenament.
- **Comparar coses diferents.** El model original no rendeix igual que la versió comprimida que baixeu, i «xhigh» vol dir més temps pensant.
- **Webs que copien rànquings.** Aneu sempre a l'original: n'hi ha moltes amb dades barrejades o endarrerides.

## Prova-ho (15 minuts)

1. Obre les dues pàgines d'Artificial Analysis i mira si els cinc primers encara són els de la taula.
2. Tria'n un que càpiga al teu equip. Troba'n el fabricant, el compte oficial i la llicència.
3. Compara'l amb el model de l'aula al [laboratori 1](labs/lab1-comparativa.md), amb les mateixes preguntes i en català.
4. Escriu si el campió també guanya a **les teves** tasques.

## Comprova què has après

??? question "Un model és el primer d'Arena. És el que menys s'equivoca?"
    No necessàriament. Arena mesura quina resposta prefereix la gent, i una resposta falsa ben escrita pot agradar més.

??? question "Per què el primer de la llista «de 4B a 40B» pot no servir-te?"
    Perquè potser no cap al teu equip, no té una llicència adequada o rendeix pitjor en català. Per això es prova.

Aquest material s'ha redactat amb l'ajuda de Claude (Anthropic), que competeix en aquests rànquings. Per això aquí no es
diu qui guanya entre els serveis de pagament: consulteu-ho a les webs originals.
