# T1 · Què és i què no és

<p class="revisio" data-revisio="2026-12-29" data-dies="365">Última revisió: <strong>29/12/2026</strong>. Aquest contingut caduca: comproveu-lo a la font oficial. <a href="https://github.com/diegogonzalez48/IA-Segura/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    La IA és programari que fa coses que associem a la intel·ligència: reconèixer una cara, traduir, escriure. La d'avui ho aconsegueix **trobant patrons en molts exemples**, no seguint instruccions escrites una a una. Que ho faci bé no vol dir que ho entengui.

## Un exemple de cada dia: la recepta i l'àvia

Hi ha dues maneres d'aprendre a fer croquetes. Una és seguir una **recepta**: tants grams, tants minuts. L'altra és passar vint anys a la cuina de l'àvia fins que les mans saben quan la massa està bé, encara que no ho sàpigues explicar.

La informàtica de sempre és la recepta. Algú ha escrit cada pas, i si surt malament es pot buscar quin pas falla. La IA d'avui s'assembla a l'àvia: ha vist milers de casos i **encerta sense tenir cap recepta escrita**. El problema arriba quan li preguntes *per què*.

## Dues maneres de fer un programa

| | Regles | Aprenentatge |
| --- | --- | --- |
| Qui decideix el criteri | Una persona, i l'escriu | Surt dels exemples |
| A la clínica | «Avisa si fa més d'un any de l'última vacuna» | «Aquesta radiografia s'assembla a les que tenien una fractura» |
| Quan falla | Es busca la regla i es corregeix | Costa saber per què |
| Va bé per a | El que es pot descriure amb exactitud | El que es reconeix però costa d'explicar |

Cap de les dues és millor. Per avisar d'una vacuna, la regla és perfecta, barata i no s'equivoca mai. Posar-hi IA seria **pitjor**.

## Les nines russes

Són paraules que es fan servir com si fossin la mateixa, i no ho són. Cada una és dins de l'anterior:

1. **Intel·ligència artificial**: qualsevol programa que fa tasques que semblen intel·ligents. També el que juga a escacs amb regles.
2. **Aprenentatge automàtic**: la part que aprèn d'exemples.
3. **Aprenentatge profund**: la que ho fa amb xarxes de moltes capes. És la que ha fet possible el salt dels últims anys.
4. **IA generativa**: la que, a més de reconèixer, **crea** text, imatges o veu. És la dels xats.

El programa que mira radiografies és del tercer grup i no xateja. El xat del web és del quart. Quan algú diu «la IA», val la pena preguntar **quina**.

## El que no és

- **No és una persona.** Diu «entenc com et sents» perquè són paraules que solen anar juntes, no perquè senti res.
- **No és un cercador.** Un xat sense connexió no busca: escriu. N'hi ha que també busquen, i llavors cal obrir l'enllaç.
- **No és general.** El model que troba fractures no sap què és un gos. La IA que faria de tot com una persona és, avui, un tema de debat i no un producte.
- **No és màgia ni és objectiva.** Darrere hi ha persones que han triat els exemples i què es considera encertar.

??? info "Per anar més enllà: per què sembla que entengui"
    El 1966, Joseph Weizenbaum va fer **ELIZA**, un programa que imitava una terapeuta tornant les frases en forma de pregunta. No tenia cap model del món. Tot i així, hi havia qui li explicava la seva vida. D'aquí ve l'**efecte ELIZA**: atribuïm una ment a qualsevol cosa que parla.

    Els models actuals fan molt més que ELIZA: resolen problemes que no havien vist i segueixen instruccions complicades. Si això és una forma de comprensió o una imitació molt bona és una pregunta **oberta**, i hi ha investigadors seriosos a les dues bandes.

    Per a qui l'ha de fer servir, la pregunta útil és una altra: **en quines condicions falla?** Això sí que es pot mesurar.

??? info "Per anar més enllà: de les regles als exemples, en quatre dates"
    | Any | Què passa |
    | --- | --- |
    | 1956 | Una trobada a Dartmouth posa nom a la «intel·ligència artificial» |
    | Anys 80 | Els **sistemes experts**: milers de regles escrites a mà. Funcionen en temes tancats i són molt cars de mantenir |
    | 2012 | AlexNet, una xarxa profunda, guanya amb molta diferència un concurs de reconèixer imatges |
    | 2017 | Es publica el **transformer**, l'arquitectura dels models de llenguatge actuals |

    Entremig hi va haver dos «hiverns»: èpoques en què es va prometre massa i els diners van desaparèixer. És un bon record per llegir titulars.

??? question "Preguntes de repàs"
    1. Explica a algú que no és d'informàtica la diferència entre una regla i un model, sense fer servir la paraula «algorisme».
    2. Digues dues tasques de la clínica que es resolen millor amb una regla i una que no.
    3. El comercial diu «la nostra IA entén els teus clients». Quina pregunta li faries?
    4. Un antivirus que compara fitxers amb una llista és IA? I un que ha après de milions de fitxers?
    5. *(Més difícil)* Si un programa respon sempre com ho faria una persona, importa si «entén»? Per a què sí i per a què no?

    ??? success "Respostes"
        1. Una idea: «la regla és una recepta; el model és algú que ha vist tants casos que ho reconeix».
        2. Amb regla: avisar de vacunes, calcular una factura. Sense: reconèixer una lesió en una imatge.
        3. Qualsevol que demani proves: «en quants casos s'equivoca, i com ho heu mesurat?».
        4. El primer no aprèn de res: és una comparació. El segon és aprenentatge automàtic.
        5. Per a una feina concreta importa si encerta i quan falla. Importa molt més si li donem responsabilitat, confiança o afecte.
