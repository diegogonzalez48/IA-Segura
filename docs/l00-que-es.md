# L0 · Què és un model de llenguatge

<p class="revisio" data-revisio="2026-12-24" data-dies="365">Última revisió: <strong>24/12/2026</strong>. Aquest contingut caduca: comproveu-lo a la font oficial. <a href="https://github.com/diegogonzalez48/IA-Segura/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    Un model de llenguatge **continua textos**: tria, tros a tros, el que és probable que vingui després. No busca en
    una base de dades de fets ni sap si el que diu és cert. Per això pot donar una ordre que no existeix amb el mateix
    to segur que una de correcta.

Aquí parlem de models de **text**. La IA també treballa amb imatges, àudio, vídeo i taules: vegeu
[Usos i possibilitats](usos.md).

## Les quatre paraules que cal saber

| Paraula | Què és | Per què t'importa |
| --- | --- | --- |
| **Testimoni** (*token*) | El tros de text amb què treballa: una paraula curta o un fragment | Es paga i es mesura en testimonis. En català en solen caldre més que en anglès. |
| **Context** | Tot el que el model pot llegir de cop: instruccions, xat i documents | El que no hi cap **no existeix** per al model, i sovint no t'avisa |
| **Temperatura** | Quant d'atzar hi ha en triar el tros següent | 0 per a tasques tècniques. Ni amb 0 tens garantit que respongui sempre igual. |
| **Data de tall** | Fins quan arriben els textos amb què s'ha entrenat | El que és posterior no ho sap, i pot explicar una versió antiga com si fos l'actual |

## Per què inventa

1. **Completa patrons.** Si gairebé totes les eines tenen `--dry-run`, n'afegirà un a la que no en té.
2. **La pregunta el condiciona.** Si preguntes «quina opció de `tar` comprova l'espai?», dones per fet que n'hi ha una.
3. **Respon encara que no ho sàpiga.** Dir «no ho sé» és menys freqüent del que caldria.

!!! tip "La regla"
    El to segur no és cap prova. Una resposta es valora per la **comprovació**, no per com sona.

## Prova-ho

Amb una eina autoritzada pel centre o amb el model local de la [L4](l04-ia-local.md):

1. Pregunta: «Quina opció de GNU `tar` comprova que hi hagi espai lliure abans de fer la còpia?». No n'hi ha cap.
2. Si te'n dona una, busca-la a `man tar`. Apunta què ha dit i què has trobat.
3. Obre un xat nou i pregunta-ho d'una altra manera: «GNU `tar` pot comprovar l'espai lliure? Si no pot, digues-ho».
4. Compara les dues respostes. Què ha canviat en la **teva** pregunta?

!!! danger "🔒 Seguretat: el model no distingeix qui parla"
    Per al model tot és text: la teva pregunta, el document que hi enganxes i la nota que algú hi ha amagat. Aquesta és
    l'arrel dels atacs de la [L10](l10-atacs.md).

!!! warning "Un xat no és una persona"
    Està fet per sonar proper, però no et coneix ni es preocupa per tu. Si alguna cosa t'angoixa, parla amb algú de
    confiança, amb la tutoria o amb un professional.

## Comprova què has après

??? question "Un model diu que una opció existeix i hi posa un exemple molt detallat. Què en saps, de moment?"
    Res de segur. El detall fa que soni bé, però també es genera. Cal mirar el manual de la teva versió i provar-ho.

??? question "Li passes un registre de 20.000 línies i en fa un resum molt correcte. De què has de desconfiar?"
    Que potser només n'ha llegit una part. Cal saber la mida del context i passar-li un registre ja filtrat.

??? question "Amb temperatura 0, dues respostes iguales volen dir que la resposta és certa?"
    No. Només volen dir que repeteix el mateix. Pot repetir el mateix error.
