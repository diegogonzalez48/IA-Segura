# Semàfor de dades

<p class="revisio" data-revisio="2026-12-24" data-dies="365">Última revisió: <strong>24/12/2026</strong>. Aquest contingut caduca: comproveu-lo a la font oficial. <a href="https://github.com/diegogonzalez48/IA-Segura/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    Abans d'escriure res en una IA, l'alumne classifica la dada. És la primera pràctica del curs i val per a tots els mòduls.

<figure markdown="span">
  [![Semàfor de dades: verd, a qualsevol eina autoritzada; groc, a la IA local; vermell, a cap IA](assets/images/semafor-dades.svg){ width="800" loading=lazy }](assets/images/semafor-dades.svg)
  <figcaption>Resum per projectar o penjar a l'aula. El detall, a la taula.</figcaption>
</figure>

| Color | Exemples | On es pot fer servir |
| --- | --- | --- |
| Verd | Documentació pública, dades inventades d'`empresa.lab`, codi propi sense secrets | Qualsevol eina autoritzada pel centre |
| Groc | Configuracions i registres del laboratori, sense noms, adreces públiques ni claus | IA local, o servei amb contracte del centre |
| Vermell | Contrasenyes, claus i testimonis; dades d'alumnes; veu, cara o fotos de persones reals; xarxa real del centre; informació de l'empresa de l'estada | Cap IA. L'empresa de l'estada pot tenir normes pròpies: cal demanar-les per escrit. |

**Una excepció: la veu.** Transcriure un àudio sí que es pot, si es compleix tot: la persona ho sap i hi està d'acord, hi ha un
motiu, es fa en **local** i l'àudio s'esborra després. Clonar una veu o una cara, mai.

**Quatre regles**

1. No s'executa cap ordre que no es sàpiga explicar.
2. Tota ordre es prova primer en una MV amb instantània.
3. Tota afirmació important es comprova a la documentació oficial.
4. Tot ús es declara: eina, finalitat, prompts i com s'ha verificat.

Canviar els noms no sempre anonimitza: una topologia, un horari o un registre poden identificar una persona o una empresa.
