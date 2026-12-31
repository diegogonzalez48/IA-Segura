# Idees per mòdul

<p class="revisio" data-revisio="2026-12-24" data-dies="365">Última revisió: <strong>24/12/2026</strong>. Aquest contingut caduca: comproveu-lo a la font oficial. <a href="https://github.com/diegogonzalez48/IA-Segura/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    Cada idea fa servir la IA com a segona opinió i acaba amb una comprovació que no depèn d'ella.

| Mòdul | Idea | Comprovació |
| --- | --- | --- |
| 0369 Sistemes operatius | Explicar un error d'arrencada a partir de `journalctl` | Reproduir i arreglar l'avaria a la MV |
| 0370 Xarxes | Trobar tres errors en una configuració de commutador preparada pel docent | `show` i proves de connectivitat |
| 0371 Maquinari | Comparar pressupostos d'un PC per a IA local | Fitxes tècniques del fabricant |
| 0371 Maquinari (3D) | Dissenyar un suport o una guia de cables en OpenSCAD amb ajuda de la IA local | [`mira_model.py`](imatge-3d.md) i mesura amb peu de rei |
| 0371 Maquinari (compra) | Comparar dues impressores o robots amb les [set preguntes al proveïdor](maquinari.md) | Només webs oficials; es compten les que queden sense resposta |
| 0372 i 0377 Bases de dades | Demanar una consulta i un índex sobre la base `empresa` | Resultat conegut i `EXPLAIN` |
| 0373 Marques | Convertir XML a JSON | Validació amb XSD i JSON Schema |
| 0374 Administració | Revisar un guió de Bash o PowerShell | ShellCheck, PSScriptAnalyzer i Bats |
| 0375 Serveis | Explicar una zona DNS o una configuració de Nginx | `named-checkzone`, `nginx -t` i `dig` |
| 0375 Serveis (àudio i vídeo) | Subtitular en local un videotutorial propi abans de publicar-lo | [Lab 6](labs/lab6-veu.md): WER i revisió de negacions i números |
| 0375 Serveis (inventari) | Fitxes d'equip amb QR servides per la intranet | [Realitat augmentada](realitat.md): cap dada sensible a la fitxa i accés comprovat |
| 0376 Aplicacions web | Buscar una injecció SQL en codi PHP propi | Prova al laboratori i consulta parametritzada |
| 0378 Seguretat | Redactar una política d'ús d'IA per a `empresa.lab` | Contrast amb el RGPD i el semàfor |
| C037 Seguretat en sistemes | Bastionar el servidor d'IA com un servei més | Lynis, escaneig de ports i registre de bastionatge |
| C038 Hacking ètic | Provar la injecció contra l'assistent propi, dins de l'abast signat | Evidència reproduïble a l'informe |
| 0379 Projecte | Estudi de viabilitat: IA local o al núvol per a una pime | Cost, riscos i matriu de decisió |
| 1708 Sostenibilitat | Fer la mateixa pregunta a un model petit i a un de gran, i comparar temps i qualitat | `ollama run --verbose` dona la durada; cal decidir si la millora ho val |
| 1665 Digitalització | Valorar l'impacte de la IA al sector (el seu RA4 ja ho demana) | Informe amb fonts |

Per situar l'activitat de 1708: segons l'[Agència Internacional de l'Energia](https://www.iea.org/reports/key-questions-on-energy-and-ai),
tots els centres de dades del món, no només els d'IA, van consumir uns 485 TWh el 2025 i se'n preveuen uns 950 el 2030.

Tres idees més per a classe:

- **«Caça la mentida»:** deu respostes tècniques, tres de falses. Guanya qui les troba i en cita la font oficial.
- **Tribunal d'eines:** cada grup defensa una eina davant d'una «empresa» amb un pressupost i unes dades concretes.
- **Museu d'errors:** un repositori amb les errades reals que la classe ha trobat, revisat cada trimestre.
