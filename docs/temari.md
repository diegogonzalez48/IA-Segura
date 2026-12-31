# Temari

<p class="revisio" data-revisio="2026-12-24" data-dies="365">Última revisió: <strong>24/12/2026</strong>. Aquest contingut caduca: comproveu-lo a la font oficial. <a href="https://github.com/diegogonzalez48/IA-Segura/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    Les 13 lliçons són d'una hora, amb la mateixa estructura que les altres guies: «En 1 minut», «Prova-ho», «Seguretat» i autoavaluació.

| Lliçó | Contingut | Què sap fer l'alumne en acabar |
| --- | --- | --- |
| [L0 · Què és un model de llenguatge](l00-que-es.md) | Testimonis, context, temperatura, per què inventa | Explica per què una resposta convincent pot ser falsa |
| [L1 · Dades i confiança](l01-dades.md) | Semàfor, conservació, entrenament, comptes personals i del centre | Revisa els ajustos d'una eina i en llegeix les condicions |
| [L2 · Comparar amb mètode](l02-comparar.md) | Mateixes tasques, rúbrica, prova a cegues, cost | Tria eina amb proves i no per la publicitat |
| [L3 · Demanar bé i verificar](l03-demanar.md) | Context, versions, format de sortida, una conversa per tasca, contrast amb `man` i documentació | Obté una resposta comprovable |
| [L4 · IA local segura](l04-ia-local.md) | Ollama com a servei, port, actualitzacions, mode sense núvol | L'instal·la i demostra què escolta i què no |
| [L5 · Triar i verificar models](l05-models.md) | Mida, quantització, llicència, origen, `safetensors` i `pickle` | Justifica un model i en comprova la procedència |
| [L6 · Servidor compartit](l06-servidor.md) | Open WebUI, servidor intermediari invers, TLS, comptes i registres | Publica el servei només a la xarxa del grup |
| [L7 · Codi generat](l07-codi.md) | Paquets inventats, secrets, ShellCheck, PSScriptAnalyzer, llicències | Revisa un guió abans d'executar-lo |
| [L8 · Registres i incidents](l08-registres.md) | Resumir i classificar alertes, falsos positius, anonimització | Combina regles fixes i IA sense delegar la decisió |
| [L9 · Preguntar a la documentació](l09-documents.md) | RAG: cerca en documents propis i cites | Detecta respostes sense suport al document |
| [L10 · Atacs a la IA](l10-atacs.md) | Injecció directa i indirecta, OWASP LLM 2026 | Reconeix l'atac i en limita els danys |
| [L11 · Agents i MCP](l11-agents.md) | Permisos, aprovació humana, aïllament, quins servidors MCP s'admeten (demostració del docent) | Explica per què un agent és un compte amb privilegis |
| [L12 · IA ofensiva i marc legal](l12-ofensiva.md) | Pesca, veu clonada, Reglament d'IA, RGPD, ús acadèmic | Aplica una política d'ús i una verificació per un segon canal |

Llista [OWASP per a aplicacions amb LLM, edició 2026](https://cloudsecurityalliance.org/blog/2026/10/21/the-owasp-top-10-for-llm-applications-2026-what-changed-and-why-it-matters): la injecció de prompts és la primera i l'excés d'autonomia, la tercera.

**Teoria** (unes 3 hores, a part de les hores del curs): [sis pàgines sense ordres](teoria/index.md), amb preguntes i respostes. També
serveixen soles, per a grups que no són d'informàtica.

**Pàgines de suport** (lectura d'uns 15 minuts cada una, a part de les hores del curs):

| Pàgina | Va bé abans de |
| --- | --- |
| [Usos i possibilitats](usos.md) | L0: la IA no és només text |
| [Hugging Face des de zero](hugging-face.md) | L5: saber llegir una fitxa abans de triar model |
| [Empreses i webs oficials](fabricants.md) | L1: qui rep les dades |
| [Veu, música, vídeo i imatge](multimedia.md) | L12 i lab 6: què és seriós, quina llicència té i com es demostra l'origen |
| [D'imatge a 3D i impressió](imatge-3d.md) | L7: codi OpenSCAD i fitxers que porten ordres |
| [Avisos dels models](avisos.md) | L5: fins quan dura un model i on es comprova |
| [Impressores, robots i equips](maquinari.md) | L11: una IA que mou una màquina també és un agent |
| [Realitat augmentada](realitat.md) | L12: què grava una ullera i qui ho ha acceptat |
| [Traduir, documents, càmeres i NPU](altres-usos.md) | L9 i lab 5: documents escanejats i text amagat |
| [Rànquings i campionats](classificacions.md) | L2: què mesura cada classificació |

**Versió curta de 8 h:** L1, L3, L4, L7, L10 i el laboratori 2 (2 h), més una hora per a la política d'ús.
