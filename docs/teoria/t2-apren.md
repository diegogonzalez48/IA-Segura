# T2 · Com aprèn

<p class="revisio" data-revisio="2026-12-29" data-dies="365">Última revisió: <strong>29/12/2026</strong>. Aquest contingut caduca: comproveu-lo a la font oficial. <a href="https://github.com/diegogonzalez48/IA-Segura/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    Una IA aprèn **mirant exemples, provant una resposta i corregint-se** una mica cada vegada, milions de vegades. El que en queda són números, no una biblioteca. Per això no pot dir d'on ha tret una cosa, i per això els exemples ho decideixen gairebé tot.

## Un exemple de cada dia: el joc de fred i calent

Algú ha amagat un objecte i tu el busques amb els ulls tapats. Cada pas, et diuen «més fred» o «més calent». No saps on és, però si corregeixes una mica a cada avís, hi acabes arribant.

Entrenar una IA és això. Se li ensenya una radiografia, diu «fractura», i se li respon «calent» o «fred». Amb cada avís mou una mica els seus números. Després de prou exemples, encerta. **Ningú no li ha dit què és una fractura.**

## Les quatre peces

| Peça | Què és | A la clínica |
| --- | --- | --- |
| **Dades** | Els exemples | Milers de radiografies amb el diagnòstic d'una veterinària |
| **Model** | Una màquina plena de números per ajustar | El programa, abans de saber res |
| **Entrenament** | El joc de fred i calent | Setmanes de càlcul, fetes per l'empresa que el ven |
| **Ús** | Donar-li un cas nou | La radiografia del gos d'avui |

L'entrenament es fa un cop i costa molt. L'ús és cada consulta. A la majoria de models, **fer-los servir no els ensenya res**: demà no recordarà el que li has corregit avui, si no hi ha una memòria a part.

## Un model de llenguatge, fet a mà

Un xat aprèn a endevinar **la paraula següent**. Es pot fer amb paper. Aquestes són totes les frases que ha vist el nostre model:

> el gat beu aigua · el gos beu aigua · el gat dorm · el gos menja pinso · el gat beu llet

Comptem què ve després de cada paraula:

| Després de… | Hi ha vist… |
| --- | --- |
| **el** | gat (3), gos (2) |
| **gat** | beu (2), dorm (1) |
| **gos** | beu (1), menja (1) |
| **beu** | aigua (2), llet (1) |

Ja pot escriure. Comença per «el», tria «gos», després «beu» i després «llet»: **«el gos beu llet»**.

Torna a mirar les cinc frases. Aquesta **no hi és**. El model no l'ha copiat ni ha mentit: ha seguit camins que coneix. És correcta, és versemblant i ningú no li ha dit mai. Això explica alhora per què la IA pot crear coses noves i per què se n'inventa.

??? info "Per anar més enllà: quina probabilitat té aquella frase"
    Es multipliquen els camins: *el → gos* (2 de 5) × *gos → beu* (1 de 2) × *beu → llet* (1 de 3) = 1/15, un **6,7 %**.

    Una de cada quinze frases que comencen per «el» seria aquesta. No és cap error estrany: és el funcionament normal.

    La **temperatura** fa més o menys probables els camins poc freqüents. Amb temperatura 0, el model triaria sempre el més freqüent, «el gat beu aigua», i no diria mai «llet».

    Els models de debò no miren només la paraula anterior, sinó milers de testimonis alhora, i no compten: calculen. El mecanisme que decideix a quines paraules cal parar atenció es diu, precisament, **atenció**. Però la feina és la mateixa: què ve després?

## Les tres etapes d'un xat

1. **Llegir molt.** Milers de milions de pàgines, endevinant la paraula següent. En surt un model que continua textos, però no conversa.
2. **Aprendre a respondre.** Persones escriuen exemples de bones respostes.
3. **Aprendre què agrada.** Es comparen respostes i es premia la preferida. D'aquí surten l'educació i les negatives, i també la mania de **donar-te la raó**.

La tercera etapa és important: el model no s'ha premiat per dir la veritat, sinó per donar respostes que algú ha valorat bé. Sovint coincideix. No sempre.

## Els exemples ho decideixen gairebé tot

Si el programa de la Rosa ha après amb radiografies de gossos i gats, davant d'una tortuga dirà alguna cosa igualment. No sap dir «això no ho he vist mai» si ningú no li ha ensenyat.

Preguntes que val la pena fer a qui ven una IA:

- Amb **quins** exemples ha après, i de quin any són?
- Qui va decidir quina era la resposta **correcta**?
- S'assemblen als **meus** casos?

??? info "Per anar més enllà: aprendre de memòria no és aprendre"
    Un estudiant que memoritza els exàmens d'altres anys treu un deu en aquells i un tres en el nou. Als models els passa el mateix, i se'n diu **sobreajust** (*overfitting*).

    Per detectar-ho, es guarda una part dels exemples i **no se li ensenyen**. Si encerta molt amb els que ha vist i poc amb els guardats, ha memoritzat.

    El parany més habitual és la **filtració**: el mateix gos, amb dues radiografies, una a cada banda. El model reconeix el gos, no la malaltia, i la nota surt inflada. Passa també amb els rànquings, quan les preguntes de l'examen ja eren a internet: vegeu [Com es fan trampes](../classificacions.md#com-es-fan-trampes).

??? question "Preguntes de repàs"
    1. Amb la taula de les cinc frases, per què el model **no** podrà escriure mai «el gat menja pinso», encara que sigui cert?
    2. Afegeix a la llista «el gat menja peix». Quines frases noves pot escriure ara?
    3. La Rosa corregeix el xat i ell diu «gràcies, ho tindré en compte». Ho farà demà?
    4. El programa de radiografies encerta el 99 % segons el venedor. Què li preguntes?
    5. *(Més difícil)* Per què un model premiat per agradar pot ser perillós per a qui busca una segona opinió?

    ??? success "Respostes"
        1. Perquè després de «gat» no ha vist mai «menja». Que sigui veritat no hi té res a veure.
        2. «El gat menja pinso» i «el gos menja peix», a més d'«el gos beu llet». Un sol exemple n'ha obert dues, i no sap quina és certa.
        3. Normalment no, si l'eina no té memòria. Ho diu perquè és el que se sol respondre.
        4. Amb quins casos s'ha mesurat, si el model ja els havia vist i si s'assemblen als seus.
        5. Perquè tendeix a confirmar el que la persona ja creu, just quan li caldria que la contradiguessin.
