# T3 · Per què s'equivoca

<p class="revisio" data-revisio="2026-12-29" data-dies="365">Última revisió: <strong>29/12/2026</strong>. Aquest contingut caduca: comproveu-lo a la font oficial. <a href="https://github.com/diegogonzalez48/IA-Segura/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    La IA s'equivoca de maneres **diferents** de les nostres: no dubta, no es posa vermella i ho diu amb la mateixa veu. Els errors no són una avaria que s'arreglarà amb la pròxima versió; formen part de com funciona. Es redueixen, es mesuren i es vigilen.

## Un exemple de cada dia: l'examen tipus test

Imagina un examen on respondre malament no resta. No saps la vuit. Què fas? La marques igualment: en blanc és un zero segur, i a l'atzar potser cola.

Ara imagina algú que ha passat la vida fent **només** exàmens així. Mai no diria «no ho sé». Investigadors d'OpenAI van explicar el 2025 que una part de les invencions ve d'aquí: les proves amb què es posa nota als models [premien endevinar més que reconèixer el dubte](https://openai.com/index/why-language-models-hallucinate/).

## Quatre errors diferents

| Error | Què passa | A la clínica |
| --- | --- | --- |
| **Invenció** | Omple el que no sap amb el que sona bé | El xat dona un horari de festius que no existeix |
| **Biaix** | Repeteix les desigualtats dels exemples | El programa de currículums prefereix els que s'assemblen als de sempre |
| **Drecera** | Aprèn una pista falsa | Detecta la marca de la clínica d'on venien els casos greus, no la malaltia |
| **Canvi** | El món ja no és com quan va aprendre | Una malaltia nova, un preu nou, una llei nova |

La **invenció** és la més coneguda. Les altres tres són pitjors, perquè **no es noten**: el resultat sembla raonable i ningú no el discuteix.

## Quan el biaix fa mal

El 2018, un estudi va provar programes comercials que endevinaven el gènere a partir d'una foto. En un d'ells, l'error amb homes de pell clara era del **0,8 %**, i amb dones de pell fosca, del **34,7 %** ([resum](https://ar5iv.labs.arxiv.org/html/2304.07175)). El 2019, l'institut de normes dels Estats Units va trobar diferències segons el grup de persones a la majoria dels algorismes de reconeixement facial que va analitzar ([NIST](https://nvlpubs.nist.gov/nistpubs/ir/2019/NIST.IR.8280.pdf)).

Ningú no ho havia programat expressament. Una de les causes és que els exemples no representaven tothom igual. I la mitjana ho **amagava**: un programa pot encertar molt en general i fallar sempre als mateixos.

La pregunta útil no és «quant encerta?», sinó «**amb qui** falla?».

## El 95 % que enganya

El comercial ofereix a la Rosa un filtre de correus fraudulents que «en detecta el 95 %». Sembla que quan avisi tindrà gairebé sempre raó. Fem els números amb 10.000 correus, dels quals 100 són fraudulents, i suposem que s'equivoca amb el 2 % dels bons:

| | Fraudulents (100) | Bons (9.900) |
| --- | --- | --- |
| Avisa | 95 | 198 |
| No avisa | 5 | 9.702 |

Avisa 293 vegades i en té raó 95: **una de cada tres**. No és un mal filtre. És que els correus bons són tants que un error petit en ells pesa més que tots els encerts.

Passa amb qualsevol cosa **poc freqüent**: fraus, malalties rares, intrusos en una xarxa. I té una conseqüència humana: després de dos-cents avisos falsos, ningú no mira el que és de debò.

??? info "Per anar més enllà: els dos errors i qui els paga"
    - **Precisió**: dels avisos, quants eren certs. Aquí, 95 de 293, un 32 %.
    - **Sensibilitat** (*recall*): dels fraus, quants n'ha trobat. Aquí, 95 de 100.

    Gairebé sempre, millorar una empitjora l'altra: si el filtre avisa per menys, troba més fraus i molesta més. On es posa el límit **no és una decisió tècnica**. Depèn de què costa cada error i de qui el paga.

    En una prova mèdica es prefereix avisar de més. En un sistema que bloqueja comptes, cada fals positiu és una persona que no pot cobrar.

??? info "Per anar més enllà: per què encadenar passos multiplica els errors"
    Si un agent encerta cada pas el 95 % de les vegades i la feina en té deu, l'encert de tot plegat, si les fallades són independents, és 0,95¹⁰ = **60 %**.

    Per això una demostració d'un sol pas impressiona i la feina sencera falla sovint. I per això els punts de control humans es posen **entre** passos, no només al final.

## Què s'hi pot fer

1. **Mesurar amb casos propis**, no amb els del fullet.
2. **Mirar per grups**, no només la mitjana.
3. **Comprovar amb una font que no sigui la IA.** Preguntar-li «n'estàs segura?» només en treu un altre text.
4. **Posar-la on un error es vegi i es pugui desfer.**
5. **Tornar a mesurar** d'aquí a uns mesos: el món canvia.

??? question "Preguntes de repàs"
    1. Per què un model pot dir una mentida i una veritat amb el mateix to?
    2. El programa de currículums no pregunta el sexe. Pot discriminar igualment? Com?
    3. A la taula del filtre, què passaria si la meitat dels correus fossin fraudulents?
    4. Digues un lloc de la clínica on un error de la IA es pugui desfer i un on no.
    5. *(Més difícil)* Un model encerta el 99 % dient sempre «no és frau». Com és possible, i què demostra?

    ??? success "Respostes"
        1. Perquè totes dues surten del mateix mecanisme: triar el que és probable que vingui després.
        2. Sí. Pot fer servir pistes que hi van lligades: una interrupció de feina, un esport, el nom d'una escola.
        3. Amb 5.000 i 5.000: 4.750 avisos certs i 100 de falsos. Tindria raó gairebé sempre. El filtre és el mateix; ha canviat la proporció.
        4. Es pot desfer: un esborrany de correu que algú revisa. No: una dosi de medicament ja administrada.
        5. Si només un 1 % són fraus, no fer res ja encerta el 99 %. Demostra que el percentatge d'encert, sol, no diu res.
