# Usos i possibilitats: no tot és text

<p class="revisio" data-revisio="2026-12-31" data-dies="90">Última revisió: <strong>31/12/2026</strong>. Aquest contingut caduca: comproveu-lo a la font oficial. <a href="https://github.com/diegogonzalez48/IA-Segura/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    Xatejar és només **una** de les coses que fa la IA. Hugging Face, el gran catàleg de models, n'ordena **prop de 50 tasques** i
    la generació de text n'és una. Per a moltes feines va millor un model **petit i especialitzat** que un xat enorme.

## El mapa

| Família | Què fa | Exemples de tasques |
| --- | --- | --- |
| **Text** | Classificar, extreure dades, traduir, resumir, cercar per significat i escriure | [Classificar text](https://huggingface.co/tasks/text-classification) · [etiquetar paraules](https://huggingface.co/tasks/token-classification) · [semblança entre frases](https://huggingface.co/tasks/sentence-similarity) |
| **Imatge i vídeo** | Reconèixer què hi ha, localitzar-ho, retallar-ho i crear imatges, vídeo o 3D | [Detectar objectes](https://huggingface.co/tasks/object-detection) · [segmentar](https://huggingface.co/tasks/image-segmentation) · [text a imatge](https://huggingface.co/tasks/text-to-image) · [text a vídeo](https://huggingface.co/tasks/text-to-video) |
| **Àudio** | Transcriure, llegir en veu alta i identificar sons | [Transcriure](https://huggingface.co/tasks/automatic-speech-recognition) · [text a veu](https://huggingface.co/tasks/text-to-speech) · [classificar àudio](https://huggingface.co/tasks/audio-classification) |
| **Multimodal** | Barrejar entrades: una pregunta sobre una captura, un PDF o un vídeo | [Imatge i text](https://huggingface.co/tasks/image-text-to-text) · [preguntar a un document](https://huggingface.co/tasks/document-question-answering) |
| **Taules i sèries** | Predir un valor, una categoria o com evolucionarà una mesura | [Classificar files](https://huggingface.co/tasks/tabular-classification) · [predir un valor](https://huggingface.co/tasks/tabular-regression) · sèries temporals |
| **Altres** | Aprendre provant, controlar robots i analitzar relacions entre elements | [Aprenentatge per reforç](https://huggingface.co/tasks/reinforcement-learning) · robòtica · grafs |

El catàleg sencer és a [huggingface.co/tasks](https://huggingface.co/tasks). Si no hi has entrat mai, comença per
[Hugging Face des de zero](hugging-face.md).

## Per a què serveix a ASIX

| Necessitat d'`empresa.lab` | Tasca | Compte amb |
| --- | --- | --- |
| Repartir els tiquets d'incidències per tipus | Classificar text | Els tiquets porten dades personals |
| Trobar noms i correus abans de compartir un registre | Etiquetar paraules | Sempre se n'escapa algun: cal revisar-ho ([L8](l08-registres.md)) |
| Cercar al manual intern encara que no es faci servir la mateixa paraula | Semblança entre frases | És la base de la [L9](l09-documents.md) |
| Passar albarans escanejats a text | Preguntar a un document | Xifres mal llegides: es comproven |
| Transcriure una reunió o subtitular un vídeo | Transcriure | Cal avisar i tenir permís per gravar |
| Llegir en veu alta una guia, per accessibilitat | Text a veu | No imitar la veu de ningú |
| Preveure quan s'omplirà un disc | Sèries temporals | Una regla senzilla pot ser suficient |
| Avisar d'un comportament estrany a la xarxa | Classificar files | Falses alarmes: primer regles, després IA ([lab 4](labs/lab4-registres.md)) |
| Comptar equips en una foto del bastidor | Detectar objectes | La foto pot ensenyar etiquetes, IP o persones |
| Fer una il·lustració per a un cartell | Text a imatge | Drets d'autor, i dir que és feta amb IA |

!!! tip "Abans de triar un model, tria la tasca"
    1. Què entra i què ha de sortir? Text, imatge, àudio, taula?
    2. **Es pot fer sense IA?** Una expressió regular o un llindar són més ràpids i es poden explicar.
    3. Si cal IA, busca primer un model especialitzat. Sol ser més petit, i alguns van bé sense gràfica.

## Models oficials per començar

No són els millors, sinó exemples amb autor conegut. **No els hem provat al curs.** Mireu la llicència de cada fitxa.

| Per a | Model | Qui el fa |
| --- | --- | --- |
| Transcriure | [Whisper large-v3-turbo](https://huggingface.co/openai/whisper-large-v3-turbo) | OpenAI (Estats Units) |
| Transcriure en **català** | [whisper-bsc-large-v3-cat](https://huggingface.co/BSC-LT/whisper-bsc-large-v3-cat) | Barcelona Supercomputing Center, projecte AINA |
| Llegir en veu alta en **català** | [Matxa v2](https://huggingface.co/BSC-LT/matxa-tts-v2-ca-multiaccent-graphemes), només ús no comercial | Barcelona Supercomputing Center, projecte AINA |
| Convertir documents escanejats | [Granite Docling V2](https://huggingface.co/ibm-granite/granite-docling-v2-500m) | IBM (Estats Units) |
| Detectar dades personals | [Presidio](https://microsoft.github.io/presidio/) (programa, no model) | Microsoft (Estats Units) |

Imatge, música, vídeo i més veus, amb empresa, país, llicència i el que descartem, a la
[comparativa multimèdia](multimedia.md). Traducció, documents i càmeres, a [altres usos](altres-usos.md).

Ollama, el programa dels laboratoris, serveix per a text i per llegir imatges, però **no en crea**. Per a la resta calen
altres programes.

!!! danger "🔒 Més possibilitats, més riscos"
    - **Emocions:** deduir-les de la cara o la veu està **prohibit als centres educatius** i a la feina, tret de motius mèdics
      o de seguretat ([Reglament d'IA](https://eur-lex.europa.eu/eli/reg/2024/1689/oj), article 5).
    - **Cares:** també està prohibit crear bases de dades facials recollint imatges d'internet o de càmeres de manera massiva.
    - **Cares i veus reals:** ni clonar-les ni animar-les, encara que sigui de broma. A classe, només veus sintètiques i
      imatges sense persones reals.
    - **Falsificacions:** qui comparteix una imatge, un àudio o un vídeo fals que sembla autèntic ha d'indicar que és
      artificial (article 50).
    - **Dades amagades:** fotos i àudios porten més dades del que sembla, com ubicació, pantalles o veus de fons. Apliqueu el
      [semàfor](semafor.md).
    - **Fitxers:** un catàleg obert té models de qualsevol. Només comptes oficials ([L5](l05-models.md)).

## Prova-ho (15 minuts, sense instal·lar res)

Per a cada cas, digues **quina tasca és**, si **es pot fer sense IA** i **quin color** té al semàfor:

1. Saber si un correu rebut és pesca de credencials.
2. Avisar quan un disc passi del 90 %.
3. Posar subtítols a un videotutorial que has gravat tu.
4. Saber si l'alumnat està atent a partir de la càmera.

??? success "Solució"
    1. Classificar text. Part del filtre es fa sense IA (SPF, DKIM, DMARC, llistes). Un correu real porta dades personals.
    2. **No cal IA:** n'hi ha prou amb un llindar. Preveure *quan* hi arribarà sí que és una sèrie temporal.
    3. Transcriure. Si només hi surt la teva veu i cap dada, és el cas més senzill. Cal revisar noms i ordres.
    4. **No es fa.** Si dedueix emocions o estats d'ànim, està prohibit. I tant si ho fa com si no, vigilar així alumnat no
      és un ús acceptable en aquest curs.

## Comprova què has après

??? question "Per què un model especialitzat pot ser millor que un xat gran?"
    Perquè fa una sola feina, sol ocupar menys i dona sempre el mateix tipus de resultat, que és més fàcil de comprovar.

??? question "Un model sap transcriure àudio. Això vol dir que pots gravar una reunió?"
    No. Que es pugui fer tècnicament no dona permís. Cal informar, tenir motiu i protegir la gravació.
