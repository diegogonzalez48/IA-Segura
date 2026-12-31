# L9 · Preguntar a la documentació

<p class="revisio" data-revisio="2026-12-24" data-dies="180">Última revisió: <strong>24/12/2026</strong>. Aquest contingut caduca: comproveu-lo a la font oficial. <a href="https://github.com/diegogonzalez48/IA-Segura/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    RAG vol dir: **primer busco** els fragments que en parlen i **després** el model respon amb aquells fragments. Redueix
    les invencions i permet citar la font, però pot buscar malament, llegir malament o citar el que no toca.

## Com funciona

<figure markdown="span">
  [![La pregunta es busca als documents; si hi ha fragments, el model respon amb cites, i si no, no es crida](assets/images/rag.svg){ width="800" loading=lazy }](assets/images/rag.svg)
  <figcaption>Dos camins: amb fragments i sense.</figcaption>
</figure>

L'exemple del curs fa la cerca amb una fórmula clàssica (BM25), sense cap model, i es pot llegir sencer en cinc minuts:
[`pregunta.py`](https://github.com/diegogonzalez48/IA-Segura/blob/main/exemples/l09-documents/pregunta.py). Les eines
comercials solen afegir-hi cerca per significat.

## Prova-ho

Primer, només la cerca:

```bash
cd exemples/l09-documents
python3 pregunta.py "Quants dies es guarden les còpies?"
python3 pregunta.py "Quin menú hi ha demà?"
```

```text
[1] copies.md · Conservació (4.51)
[2] copies.md · Calendari (1.25)
[3] copies.md · Restauració (0.87)

Els documents no en parlen.
```

A la segona pregunta el guió **ni tan sols crida el model**. És la millor manera que no s'inventi res.

Ara, amb el model:

```bash
python3 pregunta.py --respon "Quants dies es guarden les còpies diàries?"
python3 pregunta.py --respon "Es pot entrar per SSH com a root?"
```

El 24/12/2026, `granite4.2:3b` va respondre bé totes dues preguntes i, a «Qui paga les còpies?», va dir que no surt als
documents. Però **el mateix model**, en una prova anterior i amb una altra versió d'Ollama, havia dit «No surt als documents» a la
pregunta sobre l'accés com a root, quan el fragment que tenia al davant deia que està desactivat.

## Els tres punts on falla

| On | Què passa | Com es veu |
| --- | --- | --- |
| **La cerca** | No troba el fragment, o en troba un d'antic | Mira els fragments **abans** que la resposta |
| **La lectura** | El fragment és bo i el model l'entén malament | Obre la cita i llegeix-la |
| **La cita** | Cita un fragment que no diu això | El guió comprova que el número existeixi, però no que tingui raó |

!!! danger "🔒 Seguretat"
    - **Permisos.** Si el RAG llegeix documents de direcció, qualsevol que pregunti els pot arribar a veure. Cada usuari
      només ha de poder buscar en el que ja podia llegir.
    - **Documents que manen.** Un fitxer de tercers pot portar instruccions: és la [L10](l10-atacs.md).
    - **Drets d'autor.** Documents propis, o amb una llicència que ho permeti (OIA-11).
    - **Documents caducats.** Si hi ha dues versions de la mateixa política, el model no sap quina val. Retira l'antiga.

## Repte

Afegeix a la carpeta `empresa` un document que contradigui el de còpies («Les còpies diàries es guarden 7 dies»). Pregunta
una altra vegada. Què respon? Com ho hauria de resoldre una empresa?

??? success "Idees"
    Trobarà tots dos fragments i en pot triar qualsevol. No es resol amb la IA, sinó amb gestió documental: una sola
    versió vigent, amb data i responsable.

## Comprova què has après

??? question "Una resposta porta la cita [2]. Ja és fiable?"
    Encara no. Cal obrir el fragment 2 i veure que ho digui.

??? question "Què és millor: que el model digui «no surt als documents» quan sí que hi surt, o que s'ho inventi?"
    El primer error és menys perillós, perquè et fa anar a mirar. Però continua sent un error: cal mesurar-los tots dos.
