# Hugging Face des de zero

<p class="revisio" data-revisio="2026-12-25" data-dies="90">Última revisió: <strong>25/12/2026</strong>. Aquest contingut caduca: comproveu-lo a la font oficial. <a href="https://github.com/diegogonzalez48/IA-Segura/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    Hugging Face és com una **botiga d'aplicacions, però de models d'IA**. La majoria són gratuïts i hi pot publicar
    **qualsevol**. Els botons de l'esquerra són **filtres**. Per començar només en calen quatre: *Tasks* (què fa),
    *Parameters* (com és de gran), *Languages* (idioma) i *Licenses* (què en pots fer).

## Una comparació per situar-se

Pensa en un reproductor de música:

| Al reproductor | A la IA | Exemple |
| --- | --- | --- |
| La cançó | El **model**: un fitxer gran amb tot el que ha après | Granite, Qwen, Whisper |
| El format (MP3, FLAC) | El **format** del fitxer | GGUF, Safetensors |
| El programa que la reprodueix | L'**aplicació** | Ollama, LM Studio, Jan |
| Escoltar-la per internet | Un **proveïdor**: el model s'executa a casa d'un altre | *Inference Providers* |

## Què vol dir cada filtre

### Tasks: què ha de fer

El primer que es tria. Es llegeix «què entra **to** què surt»:

| Nom | En català |
| --- | --- |
| Text Generation | Escriure i xatejar |
| Image-Text-to-Text | Li ensenyes una imatge, li preguntes i respon amb text |
| Text-to-Image | Descrius una imatge i la crea |
| Text-to-Speech | Llegeix un text en veu alta |
| Automatic Speech Recognition | Escolta i transcriu |
| Any-to-Any | Barreja diverses entrades i sortides |

Totes les famílies, amb exemples d'ASIX, a [Usos i possibilitats](usos.md).

### Parameters: com és de gran

Els **paràmetres** són els números que el model ha ajustat mentre aprenia. La **B** vol dir mil milions. Més paràmetres
sol voler dir més capacitat, però també més memòria i més lentitud.

| Mida | Memòria aproximada, comprimit a 4 bits | On va |
| --- | --- | --- |
| 1B – 4B | 1 – 3 GB | Un portàtil normal |
| 7B – 9B | 5 – 7 GB | Un PC amb 16 GB |
| 27B – 35B | 18 – 24 GB | Una bona gràfica o molta memòria |
| Més de 100B | Més de 60 GB | Servidors |

Són xifres orientatives: cal sumar-hi la memòria del text que li passes i la del sistema.

### Libraries: amb quines peces està fet

Aquí hi ha barrejats **formats** i **eines de programació**. Per fer servir un model no cal conèixer-les totes:

| Nom | Què és | Et cal? |
| --- | --- | --- |
| **GGUF** | Format per a Ollama, LM Studio, Jan i llama.cpp | **Sí**, és el que buscaràs |
| **Safetensors** | Format que només guarda números, sense codi | Bon senyal |
| Transformers, PyTorch, TensorFlow | Eines per programar amb models | Només si programes |
| Diffusers | El mateix, per a imatge i vídeo | Només si programes |
| MLX, Core ML | Per a ordinadors Apple | Si tens un Mac |
| OpenVINO | Per a processadors i gràfiques Intel | Més endavant |

### Apps: amb quin programa s'obre

És la llista de programes compatibles: Ollama, LM Studio, Jan, Lemonade, Unsloth Desktop… Que un programa hi surti **no vol
dir que sigui segur ni que el curs el recomani**. N'hi ha que són **agents**, capaços d'actuar tots sols a l'equip: vegeu la
[L11](l11-agents.md) abans de tocar-los.

### Inference Providers: s'executa al núvol

!!! danger "🔒 Aquí les dades surten del teu equip"
    DeepInfra, Together AI, Fireworks, Amazon Bedrock… són empreses que executen el model als **seus** servidors. Encara que
    el model sigui obert, el que escrius viatja fins allà, i es pot haver de pagar. Si vols treballar en local, **no facis
    servir aquest filtre ni el xat de prova** de la fitxa amb dades que no siguin verdes.

### Languages: en quin idioma

Tria *Catalan* (`ca`) per trobar models que diuen que hi treballen. Ho indica qui publica el model: cal provar-ho.

### Licenses: què en pots fer

| Llicència | En poques paraules |
| --- | --- |
| Apache 2.0, MIT | Ús molt lliure, també a l'empresa. S'ha de mantenir l'avís de llicència |
| CC BY-NC | **Sense ús comercial** |
| Pròpia del fabricant | Cal llegir-la: pot tenir límits |
| Cap | Compte: sense llicència no tens permís clar per fer-lo servir |

### Other: d'on ve i com s'ha modificat

| Nom | Què vol dir | Comparació |
| --- | --- | --- |
| *Base* | El model original | La recepta original |
| *Finetunes* | Reentrenat per a una cosa concreta | La recepta, adaptada |
| *Adapters* | Un afegit petit que se suma al model base | Una nota enganxada a la recepta |
| *Quantizations* | **Comprimit** perquè ocupi menys, amb una mica de pèrdua | Una foto en JPG |
| *Merges* | Barreja de diversos models | Dues receptes juntes |
| *Drafters* | Model petit que ajuda un de gran a anar més de pressa | Qui fa l'esborrany |
| *4-bit / 8-bit precision* | Com de comprimit està. Menys bits, menys memòria i menys precisió | Qualitat del JPG |
| *Mixture of Experts* | Per a cada paraula només en treballa una part, i per això va més ràpid | Un equip on respon qui en sap |
| ***custom_code*** | Porta **codi propi que s'executa al teu equip** | Un programa desconegut |

!!! danger "🔒 `custom_code`: a classe, no"
    Per obrir aquests models cal acceptar que s'executi el codi del seu autor. És tan delicat com executar un programa
    baixat d'internet.

## Com es llegeix el nom d'un model

`Qwen/Qwen4-35B-A3B`

| Tros | Què diu |
| --- | --- |
| `Qwen/` | **Qui el publica.** És el més important: ha de ser el compte oficial |
| `Qwen4` | Família i versió |
| `35B` | Mida total: 35.000 milions de paràmetres |
| `A3B` | Només 3.000 milions treballen alhora (*Mixture of Experts*) |

Altres trossos habituals: `Instruct` o `it` (preparat per seguir instruccions), `GGUF` (el format) i `Q4_K_M` (comprimit a
uns 4 bits, el punt mitjà més habitual).

## Cinc comprovacions abans de baixar res

1. **Qui el publica?** Compte oficial, dels que hi ha a [Empreses i webs oficials](fabricants.md).
2. **Té fitxa completa?** La *model card* ha d'explicar per a què serveix i quins límits té.
3. **Quina llicència té?**
4. **Em cap a la memòria?**
5. **Quin format és?** GGUF o Safetensors. Res amb `custom_code` ni fitxers `.pkl`, `.pt` o `.bin`, que poden amagar codi
   ([explicació de Hugging Face](https://huggingface.co/docs/hub/security-pickle)).

Moltes descàrregues o molts «m'agrada» **no** són cap garantia. La comprovació completa és a la [L5](l05-models.md).

## Prova-ho (15 minuts, sense baixar res ni crear cap compte)

Busca un model que transcrigui en català:

1. Entra a [huggingface.co/models](https://huggingface.co/models).
2. A *Tasks*, tria *Automatic Speech Recognition*. Mira quants resultats hi ha.
3. A *Languages*, tria *Catalan*. Quants en queden?
4. Obre'n un del compte `BSC-LT` o `projecte-aina`. Apunta la llicència, la mida i els límits que declara.
5. Obre'n un d'un compte que no coneguis i fes-li les cinc comprovacions. El baixaries?

??? success "Què hauries d'haver vist"
    Cada filtre redueix molt la llista. Els del BSC tenen autor identificat i una fitxa que explica amb quines dades s'han
    entrenat. Del compte desconegut, la resposta depèn del que hagis trobat. Si falta l'autor, la llicència o la fitxa, **no**.

## Comprova què has après

??? question "Un model ocupa 2 GB i un altre 20 GB. El gran és sempre millor?"
    No. Si no et cap a la memòria, anirà molt lent o no s'obrirà. I un de petit i especialitzat pot fer millor una feina concreta.

??? question "El model és obert. Això vol dir que les meves dades no surten de l'equip?"
    Només si l'executes tu en local. Si fas servir un *Inference Provider* o el xat de prova, surten.

??? question "Quina diferència hi ha entre un model i una aplicació?"
    El model és el fitxer amb el que s'ha après. L'aplicació, com Ollama, és el programa que l'obre i et deixa parlar-hi.
