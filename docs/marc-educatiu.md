# Relació amb el marc educatiu català

<p class="revisio" data-revisio="2026-12-24" data-dies="90">Última revisió: <strong>24/12/2026</strong>. Aquest contingut caduca: comproveu-lo a la font oficial. <a href="https://github.com/diegogonzalez48/IA-Segura/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    El curs encaixa amb les orientacions del Departament en dades, transparència, supervisió humana i avaluació del procés. Hi ha quatre punts que obliguen a ajustar-lo o que ha de decidir cada centre, i són a la primera taula.

Aquesta pàgina surt dels documents originals: els dos d'Educació, llegits sencers, i els fragments sobre IA i joves de la guia de Salut. Els números de pàgina són els impresos. La nota de premsa del Govern no s'ha pogut obrir, però només presenta els documents i no és la norma que cal citar.

## Què cal ajustar o decidir

| Punt | Què diu el document | Proposta |
| --- | --- | --- |
| Eines al núvol | El centre ha de tenir un registre d'eines i pot consultar la llista del Departament (OIA-15, p. 20). A la [pàgina d'XTEC](https://projectes.xtec.cat/ia/), Gemini for Education, Copilot for Education i NotebookLM (ara Gemini Notebook) consten «en procés» de validació, prevista per al gener de 2027. | Començar pel bloc local. Fer servir el núvol només quan el centre l'hagi autoritzat. |
| Agents ([L11](temari.md)) | «Cal evitar fer ús de la IA agentiva» (OIA-10, p. 16). L'annex 1 hi afegeix que, si s'utilitza, se'n supervisin sempre les accions (p. 60). | Demanar el vistiplau de la direcció per a la demostració. Si no, explicar-ho amb captures. |
| Codi generat (L7) | No es recomana la IA quan l'alumnat no té prou base per validar la resposta (OIA-28, p. 31). | Fer L7 després de Bash-Segur o PowerShell-Segur, amb un primer intent propi. |
| Mode d'aprenentatge | L'alumnat hauria de tenir per defecte un mode guiat (OIA-22, p. 24). | Al servidor local, preparar una instrucció de sistema que respongui amb preguntes i pistes. |

## Què és cada font i com afecta ASIX

| Font | Pàgines i data | Com s'aplica |
| --- | --- | --- |
| [Orientacions per a l'ús de la IA als centres educatius](https://repositori.educacio.gencat.cat/handle/20.500.12694/8382#page=1) | 70 p., setembre de 2026 | Directament. És la referència principal, amb 45 orientacions codificades. |
| [El Treball de Recerca en temps d'IA](https://repositori.educacio.gencat.cat/handle/20.500.12694/8043#page=1) | 24 p., octubre de 2026 | Per analogia, a 0379. És un document de batxillerat. |
| [Recomanacions per a una digitalització amb salut (+ conscient)](https://web.gencat.cat/content/dam/webgencat/documents/la-generalitat/com-ens-organitzem/departaments/salut/novetats/2026/09/guia-preliminar-tecnologies-digitals-.pdf) | 334 p., 2026 | Té un capítol de 16 a 18 anys i un de més de 18, amb recomanacions per a centres de formació postobligatòria. |
| [Full de ruta d'IA en l'àmbit educatiu](https://govern.cat/salapremsa/notes-premsa/903164/educacio-fp-presenta-full-ruta-materia-dia-lambit-educatiu) | Nota de premsa, desembre de 2026 | Context. No consultada. |

## Orientacions d'IA als centres

| Codi i pàgina | Què demana | Com es compleix al curs |
| --- | --- | --- |
| OIA-02 i 16 (p. 12 i 20) | De 14 a 18 anys, recomana l'autorització de la família com a garantia addicional. Pot ser obligatòria si ho exigeixen les condicions de l'eina. | Revisar les edats del grup i fer servir el model de l'annex 5 (p. 67) |
| OIA-03 (p. 13) | No introduir dades personals pròpies ni d'altres | Semàfor, L1 i L8 |
| OIA-05 (p. 14) | Més requisits per als usos d'alt risc: admissió, avaluació, orientació i vigilància de proves | Cap activitat del curs en fa ús |
| OIA-07 i 31 (p. 15 i 33) | Informar i declarar l'ús, tant el docent com l'alumnat, amb una escala per activitat | Nivells 0, 1 i 2, i declaració |
| OIA-08 (p. 15) | Desactivar l'entrenament i la memòria persistent | L1 i fitxa d'ajustos de cada eina |
| OIA-09 (p. 16) | Tenir en compte l'impacte ambiental | L5: triar el model més petit que serveixi |
| OIA-11 (p. 16) | Respectar la propietat intel·lectual | L9: documents propis o amb llicència que ho permeti |
| OIA-12 (p. 17) | Diu que les IA locals poden ser una bona alternativa «en un futur pròxim», perquè no envien les dades a servidors externs | L4 a L6. No eximeix de complir la resta d'orientacions. |
| OIA-15 (p. 19) | Marc d'ús responsable, dins de l'estratègia digital que aprova el consell escolar, i procediment d'incidents | Cada centre ha de comprovar si el té. L8 pot fer servir el procediment com a cas pràctic. |
| OIA-21 (p. 23) | Tractar la delegació cognitiva, la dependència afectiva i els hipertrucatges | L0 i L12 |
| OIA-29 (p. 31) | Verificar sempre el que genera la IA | És el fil conductor del curs |
| OIA-36 (p. 37) | Avaluar el procés més que el producte | Registre de verificació i defensa oral |
| OIA-37 (p. 39) | La IA no avalua ni qualifica. Cap treball creatiu de l'alumnat a la IA; la resta, pseudonimitzada. | El docent corregeix. La IA pot ajudar a fer la rúbrica. |
| OIA-38 (p. 40) | Desaconsella els detectors d'IA | No se'n fan servir. En cas de dubte, es pregunta a l'alumne. |

El document també recomana la guia [La intel·ligència artificial al vostre ordinador personal](https://www.softcatala.org/ia-local/), de Softcatalà (p. 48), i un [informe de l'IIIA-CSIC sobre la IA a la formació professional](https://www.iiia.csic.es/media/filer_public/51/01/51014b6c-5804-4ec6-9d18-44e536d5b3cb/aea_informe-inteligencia-artificial-fp_esp_final_compressed.pdf) (p. 58). El segon és a [la secció de més avall](#informe-del-csic-sobre-la-ia-a-la-formacio-professional). La guia de Softcatalà no l'hem revisada.

## Treball de Recerca, traslladat a 0379

| Orientació per al batxillerat | Pàgina | Proposta per al projecte intermodular |
| --- | --- | --- |
| La IA ajuda amb idees, fonts, dades i revisió, però no substitueix la reflexió ni l'anàlisi | 6 | Nivell 2. Les decisions de disseny les justifica l'equip. |
| El tutor segueix l'ús de la IA a les trobades periòdiques | 7 | Revisar el registre a cada fita |
| Fer servir la IA després i no abans, per evitar que condicioni el text | 10 | L'avantprojecte comença amb un esborrany sense IA |
| Molt de compte en l'anàlisi de dades: la IA pot fallar en fórmules | 12 | Els càlculs del pressupost es fan al full de càlcul |
| Quadern amb eina i versió, propòsit, prompts, verificació i límits | 14 | Annex «Declaració d'ús d'IA» de la memòria |
| La IA no és una font bibliogràfica; se'n declara l'ús | 15 | No s'accepta com a referència al marc teòric |
| La defensa oral verifica l'autoria, i el tribunal pot preguntar per la IA | 17–18 | Afegir una pregunta sobre la IA al banc de la defensa |
| Llista de comprovació de l'ús ètic | 21 | Base per a un indicador de la rúbrica |

Són propostes: cada departament ha de validar-les abans de canviar cap programació.

**Model de declaració**, amb els camps del quadern (p. 14):

| Camp | Exemple |
| --- | --- |
| Eina i versió | Ollama amb `qwen3.5:4b`, 12/1/2027 |
| Propòsit | Revisar un guió de còpies |
| Prompts i com s'han adaptat | «Quins errors té aquest guió?», i després amb la versió de Bash |
| Resultat i verificació | Comprovació d'espai lliure, verificada amb ShellCheck i una restauració a la MV |
| Límits o biaixos trobats | Proposava una opció de `tar` inexistent |

## Guia de Salut

La guia sí que parla d'IA, tant en el capítol de 16 a 18 anys com en el de més de 18.

| Què diu | Pàgina | Aplicació al curs |
| --- | --- | --- |
| Fer servir els assistents com a suport, sense renunciar al propi criteri, i saber identificar continguts generats | 278 | «Caça la mentida» i L12 |
| Tancar els xats d'IA mentre s'estudia, o fer-los servir puntualment | 290 | Moments de pràctica marcats com a nivell 0 |
| Buscar suport en persones properes abans que en un xat | 295 | Dir-ho a L0 i recordar qui és el tutor o tutora |
| Senyals d'alerta: consultar la IA per a decisions quotidianes o tractar-la com una amistat | 299 | El docent els coneix i ho comunica a la tutoria |
| Més de 18 anys: els serveis d'IA funcionen amb les dades que s'hi comparteixen | 319 | Semàfor i L1 |
| Entorn laboral: preservar el criteri professional en les decisions complexes | 324 | Regla 1: no executar res que no es sàpiga explicar |
| Centres postobligatoris: combinar canals digitals i presencials, i fixar franges d'interacció digital | 337–339 | Defensa oral i cap lliurament de nit |
| Reservar moments sense assistents d'IA | 352 | Una sessió pràctica sense IA a cada bloc |

## Informe del CSIC sobre la IA a la formació professional

«La inteligencia artificial en la formación profesional. Oportunidades y riesgos», de Núria Vallès Peris i Víctor Bermejo
(IIIA-CSIC, amb Ayuda en Acción), 126 pàgines
([PDF](https://www.iiia.csic.es/media/filer_public/51/01/51014b6c-5804-4ec6-9d18-44e536d5b3cb/aea_informe-inteligencia-artificial-fp_esp_final_compressed.pdf)).
És la font més propera a ASIX: enquesta 549 alumnes de grau superior i 355 docents d'FP.

| Què han trobat | Pàgina | Què en fem al curs |
| --- | --- | --- |
| El 90 % de l'alumnat de grau superior ha fet servir IA generativa, i el 43 % ho fa sovint | 74 i 118 | No té sentit fer veure que no hi és: nivells 0, 1 i 2 a cada activitat |
| Gairebé el 40 % diu que ningú no els n'ha parlat a classe | 83 | L0 i L1, abans de tocar cap eina |
| Només el 6 % ha treballat biaixos i al·lucinacions, i el 14,5 % la protecció de dades | 83 | «Caça la mentida» (L3), semàfor (L1) i lab 1 |
| Qui consulta més llibres i manuals fa servir menys la IA | 81 i 119 | La verificació sempre passa per `man` i la documentació |
| El professorat veu poc vigents els deures i els treballs individuals, i vigents l'exposició oral i la pràctica | 49 i 52 | Defensa oral i evidències fetes a classe |
| Alumnes que ho han fet tot amb la IA es troben que a l'examen no saben programar | 64 | Primer intent sense IA (L7) |

De les cinc maneres d'adaptar l'avaluació que descriu (p. 119), el curs en combina tres: avaluar el **procés a classe**,
**preguntar oralment** sobre el que s'ha lliurat i ensenyar un **ús crític**. No es basa en endevinar qui ha fet servir IA.

| Recomanació de l'informe | Pàgina | Al curs |
| --- | --- | --- |
| Que la IA s'ajusti a les prioritats de l'FP, i no al revés | 121 | Cada activitat parteix d'un mòdul i no d'una eina |
| Competència crítica, i no només saber fer anar eines | 122 | És l'objectiu de les 13 lliçons |
| Criteris comuns de centre | 122 | La [plantilla de política](plantilles.md#politica-dus-dia-per-a-una-empresa) pot servir per començar la conversa al claustre |
| No automatitzar la tutoria ni l'orientació | 122 | Cap activitat ho fa |
| Repensar l'avaluació i la relació entre teoria i pràctica | 123 | Es puntua la verificació, no el text |

!!! note "Com llegir aquestes dades"
    Són enquestes en línia, i els autors demanen cautela: és un estudi acotat, que no separa les famílies professionals ni els
    territoris (p. 115). El PDF és de juliol de 2025, i en aquest camp un any i mig és molt. Se n'han llegit les enquestes, les
    conclusions i les recomanacions; no, sencers, els capítols de bibliografia i d'entrevistes.

## Formació prèvia del docent

L'etapa bàsica del marc de competència digital docent en IA és condició prèvia per fer servir la IA a l'aula (Orientacions, p. 27). A [XTEC](https://projectes.xtec.cat/ia/) hi ha un curs obert de 15 h, sense certificació: «La intel·ligència artificial i l'educació: un binomi de futur».
