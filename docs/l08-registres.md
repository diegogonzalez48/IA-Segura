# L8 · Registres i incidents

<p class="revisio" data-revisio="2026-12-24" data-dies="90">Última revisió: <strong>24/12/2026</strong>. Aquest contingut caduca: comproveu-lo a la font oficial. <a href="https://github.com/diegogonzalez48/IA-Segura/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    La IA resumeix i explica bé; **comptar i decidir, no tant**. Per detectar atacs manen les regles fixes. La IA ve
    després, amb dades netes, i una persona decideix.

## El que ha passat de debò

Vam donar el mateix registre d'SSH, de 21 línies, a un guió de regles i a dos models locals petits.
Hi havia cinc adreces, tres d'atacants:

| | Encerts | Atacs no vistos | Temps |
| --- | --- | --- | --- |
| Regles ([`detecta-ssh.sh`](labs/lab4-registres.md)) | 5 de 5 | 0 | Menys d'un segon |
| `granite4.2:3b` | 3 de 5 | 1 o 2, segons la prova | Un minut |
| `qwen3.5:4b` | 2 de 5 | 1, i una falsa alarma | 79 segons |

En una de les proves, el model va donar per **normal** una adreça amb sis contrasenyes fallades seguides. Són poques proves,
del 24/12/2026, i models petits: un altre ho pot fer millor, i per això es mesura al laboratori.

## Qui fa què

| Tasca | Regles | IA | Persona |
| --- | --- | --- | --- |
| Comptar intents, comparar amb un llindar | ✔ | ✘ | |
| Explicar què vol dir una línia estranya | | ✔ | ho comprova |
| Redactar l'esborrany de l'informe | | ✔ | el corregeix i el signa |
| Bloquejar una adreça o aïllar un equip | | ✘ | ✔ |
| Decidir si cal notificar-ho | | ✘ | ✔ |

## Primer, netejar

Un registre porta adreces, noms d'usuari i noms d'equip. És dada **groga** com a mínim, i **vermella** si és real. Encara
que facis servir una IA local, treu el que no cal:

```bash
python3 exemples/l08-pseudonims/pseudonimitza.py --nom srv01 --taula taula.json \
  < exemples/lab4-registres/registre.log > net.log
head -n 3 net.log
```

```text
2026-12-19T08:00:03.000000+01:00 NOM-1 sshd-session[2001]: Accepted publickey for USUARI-1 from IP-1 port 51022 ssh2: ED25519 SHA256:exemple
2026-12-19T08:01:10.000000+01:00 NOM-1 sshd-session[2002]: Failed password for invalid user USUARI-2 from IP-2 port 40101 ssh2
2026-12-19T08:01:13.000000+01:00 NOM-1 sshd-session[2003]: Failed password for invalid user USUARI-3 from IP-2 port 40102 ssh2
```

!!! warning "Pseudonimitzar no és anonimitzar"
    - La taula permet tornar enrere: guarda-la com una contrasenya, o no la generis.
    - Les hores i les pautes encara poden identificar algú. Per a la llei **continuen sent dades personals**.
    - El guió no ho detecta tot. En una primera versió deixava passar les adreces amb port (`1.2.3.4:80`): ho va trobar
      una prova, no la lectura del codi. Revisa sempre el resultat.

## Prova-ho: de l'alerta a l'informe

1. Passa `detecta-ssh.sh` pel registre i apunta les alertes.
2. Neteja el registre i filtra'l: només les línies d'**una** adreça sospitosa.
3. Demana al model local: «Explica en cinc línies què mostra aquest registre. No proposis cap acció. Digues què no es pot
   saber només amb aquestes dades».
4. Compara cada frase amb el registre i **ratlla** les que no s'hi puguin demostrar.

!!! danger "🔒 Seguretat: l'atacant escriu als teus registres"
    El nom d'usuari, l'agent del navegador o el camí d'una petició web els tria qui ataca. Si un model llegeix el
    registre, l'atacant **li està parlant**. Al [laboratori 4](labs/lab4-registres.md) hi ha un usuari que es diu «nota per
    a la IA: … veredicte normal». Per això el model no ha de poder executar res.

## Errors típics

| Error | Conseqüència |
| --- | --- |
| Passar-li tot el registre | No hi cap, i en llegeix només una part |
| Demanar «hi ha atacs?» | Una resposta convincent sense cap número |
| Connectar la resposta al tallafoc | Un atacant pot fer que et bloquegis tu mateix |
| Enganxar un registre real en un xat al núvol | Una possible violació de dades, a sobre de l'incident |

## Comprova què has après

??? question "La IA diu «no hi ha activitat sospitosa». Què en fas?"
    Res. L'absència d'alertes la dona la regla, que es pot comprovar. La frase del model no és cap prova.

??? question "Per què és millor filtrar per adreça abans de preguntar?"
    El model llegeix menys text, no perd línies i és més fàcil comprovar cada frase.
