# Problemes i com evitar-los

<p class="revisio" data-revisio="2026-12-24" data-dies="180">Última revisió: <strong>24/12/2026</strong>. Aquest contingut caduca: comproveu-lo a la font oficial. <a href="https://github.com/diegogonzalez48/IA-Segura/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    Cap llista és completa, però aquests són els problemes que el curs ha de tractar.

| Problema | Què pot passar | Mesura |
| --- | --- | --- |
| Respostes inventades | Opcions o ordres que no existeixen, dites amb seguretat | Contrast amb la documentació i prova en MV |
| Informació antiga | Instruccions per a una versió fora de suport | Indicar sempre versió i sistema |
| Fuga de dades | Claus, registres o dades d'alumnes al núvol | Semàfor, compte del centre, entrenament desactivat |
| Paquets inventats | Algú registra el nom amb codi maliciós | Comprovar el paquet, l'autor i la data abans d'instal·lar |
| Codi insegur | Permisos excessius, injeccions, secrets escrits | Anàlisi estàtica i revisió per una persona |
| Servidor local obert | Qualsevol el fa servir o n'extreu dades | `127.0.0.1`, servidor intermediari amb autenticació, pedaços |
| Model maliciós | Execució de codi en carregar un fitxer `pickle` | Origen conegut, `safetensors` o GGUF, i programari al dia |
| Injecció de prompts | Un document o un registre dona ordres al model | Tractar tot text extern com a no fiable; la IA no executa res |
| Agents amb massa permisos | Esborrar, enviar o comprar sense voler | Mínim privilegi, MV aïllada i aprovació humana |
| Biaixos | Un tracte injust en triar o valorar persones | No fer servir la IA per decidir sobre persones |
| Dependència | L'alumne aprova sense saber-ne o fa servir el xat com a suport emocional | Proves sense IA i defensa oral; davant d'un malestar, parlar amb la tutoria o un professional |
| Desigualtat | Qui paga té millor eina | Tot el curs es pot fer amb eines gratuïtes |
| Cost i canvis del servei | Preus, límits o models diferents a mig curs | Exercicis que no depenguin d'una sola eina |
| Llicències i autoria | Codi o models amb condicions no llegides | Revisar la llicència i declarar l'ús |
| Suplantació | Correus, veu o vídeo falsos molt creïbles | Verificar per un segon canal |
| Consum d'energia | Fer servir un model gran per a una tasca trivial | Triar el model més petit que resolgui la tasca |

## Tres dades per obrir el debat

- La fallada CVE-2026-7482 d'Ollama permetia llegir memòria del servidor sense autenticar-se. Es va corregir a la 0.17.1, però per fallades posteriors avui cal la 0.35.0 o una de més nova ([Cloud Security Alliance](https://labs.cloudsecurityalliance.org/research/csa-research-note-exposed-ollama-third-party-occupation-2026/)).
- En una mostra de novembre de 2026, 4.209 de 7.675 servidors d'Ollama exposats tenien rastres de tercers (mateixa font).
- Un estudi amb 16 models va trobar com a mínim un 5,2 % de paquets inventats en els comercials i un 21,7 % en els oberts ([arXiv 2406.10279](https://arxiv.org/html/2406.10279v2)). És de models anteriors als actuals, però el problema continua.
