# L12 · IA ofensiva i marc legal

<p class="revisio" data-revisio="2026-12-24" data-dies="90">Última revisió: <strong>24/12/2026</strong>. Aquest contingut caduca: comproveu-lo a la font oficial. <a href="https://github.com/diegogonzalez48/IA-Segura/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    La IA fa més barats els atacs de sempre: correus sense faltes, veus clonades, imatges falses. La defensa no és
    «mirar-ho bé», perquè ja no es nota. La defensa és **verificar per un segon canal** i tenir normes escrites.

## Què ha canviat i què no

| Atac | Abans | Ara |
| --- | --- | --- |
| Pesca (*phishing*) | Faltes i traduccions dolentes | Text correcte, en català i personalitzat |
| Suplantació per telèfon | Calia un bon actor | N'hi ha prou amb un fragment de veu publicat |
| Vídeo o imatge falsos | Feina d'especialista | A l'abast de tothom |
| Codi maliciós | Calia saber-ne | Més fàcil d'adaptar, però els sistemes al dia i el mínim privilegi continuen funcionant |

Quines eines generen veu, vídeo i imatge, i què demostren les marques d'origen, a la [comparativa multimèdia](multimedia.md).

## El segon canal

Si una petició demana **diners, claus, dades o pressa**, no es respon pel mateix canal:

1. Atura't. La pressa és part de l'atac.
2. Truca o escriu a la persona pel contacte que **ja tenies**, no pel del missatge.
3. Pregunta la paraula clau acordada, si n'hi ha.
4. Si no ho pots verificar, no ho facis. Cap cap seriós et castigarà per haver-ho comprovat.

L'[INCIBE](https://www.incibe.es/linea-de-ayuda-en-ciberseguridad/casos-reales/nuevo-metodo-de-fraude-usando-la-voz-de-un-familiar-creada-con-inteligencia-artificial)
recomana acordar una paraula clau amb la família i els amics. La seva línia d'ajuda és el **017**.

## Prova-ho: el simulacre sobre paper

Per grups, sense gravar ni imitar **cap persona real**. A `empresa.lab`, comptabilitat rep una trucada amb la veu de la
directora: vol una transferència de 4.800 € abans de les 14 h, i diu que està reunida i no pot parlar.

1. Quins senyals hi ha que no depenen de la veu?
2. Escriviu el procediment de verificació en un màxim de cinc línies.
3. Quina mesura **tècnica** ho hauria aturat encara que la persona s'ho cregués?

??? success "Idees per a la solució"
    1. Pressa, import, canvi de procediment i impossibilitat de tornar la trucada.
    2. Tornar la trucada al número de l'agenda interna, paraula clau, i una segona persona que ho aprovi.
    3. Doble signatura per a transferències i límit diari al banc.

!!! danger "🔒 Seguretat i respecte: el que no es fa, ni per practicar"
    - Clonar la veu, la cara o l'estil d'una persona real, encara que sigui «de broma» o hagi dit que sí.
    - Generar correus de pesca creïbles contra persones reals. A classe se n'**analitzen**.
    - Crear imatges íntimes falses. Fa molt de mal i pot ser delicte. Si et passa, no és culpa teva: explica-ho a un
      adult de confiança o al centre, i truca al 017.

## Les normes que toquen el curs

| Norma | El que has de recordar |
| --- | --- |
| **RGPD i LOPDGDD** | Calen una base legal i un contracte abans de donar dades personals a un proveïdor d'IA. Les violacions de seguretat amb risc es notifiquen a l'autoritat en 72 hores. |
| **Reglament europeu d'IA** | Prohibeix alguns usos, exigeix més als d'alt risc i obliga a la transparència: per exemple, avisar que parles amb una IA |
| **Contracte i normes de l'empresa** | L'empresa de l'estada pot prohibir-ne l'ús. Pregunta-ho **abans** i per escrit |
| **Drets d'autor i llicències** | Generar no vol dir ser-ne l'autor. Declara-ho |
| **Codi penal** | Accedir a un sistema sense permís és delicte, amb IA o sense |

Dates i enllaços, a [Normativa](normativa.md). És un resum per a classe, no assessorament jurídic.

## Activitat final: la política d'ús d'`empresa.lab`

Amb la [plantilla de política](plantilles.md#politica-dus-dia-per-a-una-empresa), cada grup n'escriu una d'**una sola
pàgina**. Una altra persona la prova amb tres casos: puc resumir un correu d'un client? Puc demanar un guió? Puc connectar
un agent al meu correu? Si la política no respon clarament, s'ha de reescriure.

## Comprova què has après

??? question "Per què ja no serveix el consell de «mira si hi ha faltes d'ortografia»?"
    Perquè qualsevol eina escriu sense faltes. Cal mirar què demana el missatge i verificar-ho per un altre canal.

??? question "Una empresa penja una llista de prohibicions d'IA de deu pàgines. Quin problema té?"
    Que ningú no la llegirà. Una bona política diu què sí que es pot fer, amb quina eina, amb quines dades i a qui preguntar.
