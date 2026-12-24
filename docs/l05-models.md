# L5 · Triar i verificar models

<p class="revisio" data-revisio="2026-12-24" data-dies="90">Última revisió: <strong>24/12/2026</strong>. Aquest contingut caduca: comproveu-lo a la font oficial. <a href="https://github.com/diegogonzalez48/IA-Segura/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    Baixar un model és com baixar un programa: **qui l'ha fet, d'on ve i què pot fer** importen més que el nombre de
    descàrregues. I el millor model és el **més petit** que resol la teva tasca.

## Llegir el nom d'un model

`granite4.2:3b` vol dir: família `granite4.2`, etiqueta `3b` (uns 3.000 milions de paràmetres). Amb `ollama show` es veu
la resta:

```text
  Model
    architecture        granite
    parameters          3.7B
    context length      131072
    quantization        Q4_K_M
  License
    Apache License Version 2.0
```

| Dada | Què et diu |
| --- | --- |
| **Paràmetres** | La mida del model: més paràmetres, en general més capacitat i més memòria |
| **Quantització** | Quants bits per paràmetre. `Q4` ocupa molt menys que l'original, a canvi de perdre una mica de precisió |
| **Context** | El màxim teòric. Fer-lo servir tot demana molta memòria |
| **Llicència** | Què pots fer-ne. «Obert» no vol dir sempre «lliure» |

**Regla ràpida de memòria:** la mida de la descàrrega més uns quants gigues per al context i el sistema. Si no hi cap,
va lentíssim. Taula per equips, a [Eines en local](local.md#quin-model-cap-a-cada-pc).

## El format importa

| Format | Risc |
| --- | --- |
| `pickle` (`.bin`, `.pt`, `.ckpt`) | **Pot executar codi en carregar-lo.** No l'obriu si no és vostre |
| `safetensors` | Només dades. És l'opció segura per a l'original |
| GGUF | Només dades, però porta una **plantilla** de conversa que pot amagar instruccions, i han sortit fallades als programes que el llegeixen |
| Qualsevol amb `trust_remote_code=True` | Executa el codi del repositori: no |

## La cadena de confiança

1. Busca el nom al **web del fabricant**, no en un vídeo ni un cercador.
2. A Ollama, tria noms **sense usuari** al davant. `usuari/model` és de la comunitat.
3. Mira la plantilla i la llicència: `ollama show --template granite4.2:3b`.
4. Apunta l'identificador d'`ollama list`. El de `granite4.2:3b` era `40577dc168a3` el 24/12/2026. Si és un altre, el
   model ha canviat: torna'l a revisar.
5. El docent el baixa **una vegada** i el reparteix.

La llista de models recomanats i el «checked» de cada catàleg són a [Models oficials](models.md).

## Prova-ho: què protegeix una signatura

Un hash diu si el fitxer ha canviat. Una **signatura** diu, a més, **qui** el va publicar. Es pot veure sense baixar cap
model:

```bash
python3 -m venv ~/signa && . ~/signa/bin/activate
pip install model-signing certifi pyopenssl      # la versió 1.1.1 no instal·la sola les dues últimes
mkdir model && echo "pesos" > model/pesos.safetensors

openssl ecparam -name prime256v1 -genkey -noout -out privada.pem
openssl ec -in privada.pem -pubout -out publica.pem
model_signing sign key model --signature model.sig --private_key privada.pem
model_signing verify key model --signature model.sig --public_key publica.pem

echo "canvi" >> model/pesos.safetensors
model_signing verify key model --signature model.sig --public_key publica.pem
```

```text
Signing succeeded
Verification succeeded
Verification failed with error: Signature mismatch: ["Hash mismatch for 'pesos.safetensors': …
```

??? info "Amb un model de debò (ampliació, sense provar)"
    IBM signa els repositoris de Granite. Dins de la carpeta baixada de Hugging Face, la seva
    [documentació](https://www.ibm.com/granite/docs/model-standards/signature-verification) indica:

    ```bash
    python -m model_signing verify sigstore --signature model.sig \
      --ignore-paths .git --ignore-paths .gitattributes \
      --identity Granite.Preview@ibm.com \
      --identity_provider https://sigstore.verify.ibm.com/oauth2 .
    ```

    Verifica **aquells** fitxers, no la còpia que baixa Ollama.

!!! danger "🔒 Seguretat: la signatura no jutja el contingut"
    Un model signat pot respondre malament, tenir biaixos o obeir una injecció. La signatura només evita que te'l
    canviïn pel camí.

!!! tip "Impacte ambiental"
    Un model gran gasta més energia per a cada resposta. Si el petit fa la feina, tria el petit (OIA-09).

## Demostració del docent: ajustar un model

Eines com Unsloth permeten entrenar un model amb dades pròpies. Per a ASIX n'hi ha prou amb saber que cal una gràfica
compatible, que **les dades d'entrenament es poden recuperar** en part de les respostes (mai dades personals) i que
aquestes eines carreguen models de tercers: només en una màquina aïllada.

## Comprova què has après

??? question "Un model amb un milió de descàrregues i cap informació de l'autor. El baixes?"
    No. Les descàrregues es poden inflar i no diuen qui l'ha fet.

??? question "Per què convé que el docent reparteixi el model en comptes que cadascú el baixi?"
    Tothom fa servir el mateix fitxer comprovat, no se satura la xarxa i, si hi ha un problema, se sap quin és.
