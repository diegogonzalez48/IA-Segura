# Laboratoris

<p class="revisio" data-revisio="2026-12-24" data-dies="90">Última revisió: <strong>24/12/2026</strong>. Aquest contingut caduca: comproveu-lo a la font oficial. <a href="https://github.com/diegogonzalez48/IA-Segura/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    Sis laboratoris, 9 h en total, amb dades inventades i dins de la xarxa aïllada. Cada un acaba amb una evidència que es
    pot comprovar.

| Laboratori | Hores | Què es fa | Evidència |
| --- | --- | --- | --- |
| [1 · Comparativa a cegues](labs/lab1-comparativa.md) | 2 | Deu tasques d'ASIX a dues eines o més, puntuades sense saber de qui és cada resposta | Taula de puntuació i recomanació raonada |
| [2 · Servidor d'IA bastionat](labs/lab2-servidor.md) | 2 | Ollama tancat a l'equip, Nginx amb TLS, contrasenya, límits i llista blanca | Comprovació des d'una altra màquina: el que ha de fallar, falla |
| [3 · El paquet fantasma](labs/lab3-paquet.md) | 1 | Revisar un guió generat amb set problemes | Guió corregit i motiu de cada canvi |
| [4 · Regles contra IA](labs/lab4-registres.md) | 2 | El mateix registre SSH, amb regles i amb un model, i un atacant que parla a la IA | Encerts, falses alarmes i prova de control |
| [5 · El document que mana](labs/lab5-document.md) | 1 | Mesurar quantes vegades un model obeeix un document | Prova abans i després de cada defensa |
| [6 · La transcripció que canvia l'ordre](labs/lab6-veu.md) | 1 | Transcriure un missatge en català, sense núvol, i mesurar els errors | Resultats amb i sense soroll, i norma per a l'empresa |

## Abans de començar

```bash
git clone https://github.com/diegogonzalez48/IA-Segura.git
cd IA-Segura
python3 proves/prova_exemples.py      # no necessita cap model: ha d'acabar amb OK
```

- Màquina virtual amb **Ubuntu 26.04**, instantània feta i sense dades reals.
- Ollama instal·lat com a la [L4](l04-ia-local.md) i el model repartit pel docent ([L5](l05-models.md)).
- Els guions només parlen amb el **mateix equip**: rebutgen servidors remots i models al núvol.

## Què s'ha provat i què no

Cada mes, i a cada canvi, el repositori executa els exemples amb Ollama i models de debò
([resultats](https://github.com/diegogonzalez48/IA-Segura/actions/workflows/model-real.yml)).

| Part | Estat el 24/12/2026 |
| --- | --- |
| Guions dels labs 1, 3, 4 i 5 i de les lliçons 8 i 9 | Provats. Els d'IA, amb `granite4.2:3b`; els labs 1 i 4, també amb `qwen3.5:4b` |
| Servei d'Ollama tancat i comprovació del servidor (lab 2) | Provats a Ubuntu 26.04 |
| Nginx del lab 2 | Provat amb un Ollama de mentida |
| Tallafoc i dues màquines (lab 2) | **Sense provar** |
| Open WebUI ([L6](l06-servidor.md)) | Engegat i comprovat que és tancat. La cadena sencera amb Nginx i navegador, **sense provar** |
| Mesura del lab 6 | Provada el 31/12/2026, amb veu i transcriptor de mentida. Amb Piper i Whisper, **sense provar** |
| Sessions amb alumnat i temps de cada fase | **Sense provar** |
