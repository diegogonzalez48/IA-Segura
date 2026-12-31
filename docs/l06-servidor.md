# L6 · Servidor compartit

<p class="revisio" data-revisio="2026-12-24" data-dies="30">Última revisió: <strong>24/12/2026</strong>. Aquest contingut caduca: comproveu-lo a la font oficial. <a href="https://github.com/diegogonzalez48/IA-Segura/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    Si un grup vol compartir la IA, no s'obre Ollama a la xarxa: s'hi posa **al davant** una web amb comptes i TLS.
    Open WebUI en porta, però també moltes funcions que convé apagar, perquè poden executar codi.

## L'esquema

<figure markdown="span">
  [![Navegador, Nginx, Open WebUI i Ollama en cadena, amb el port de cada connexió](assets/images/cadena-openwebui.svg){ width="800" loading=lazy }](assets/images/cadena-openwebui.svg)
  <figcaption>Cada fletxa és l'única entrada a la peça següent.</figcaption>
</figure>

Cada peça fa una sola cosa, i Ollama no és accessible des de cap altra banda.

## El fitxer de Compose

```yaml
--8<-- "exemples/l06-webui/compose.yaml"
```

| Decisió | Per què |
| --- | --- |
| Ollama en una xarxa `internal` sense `ports` | Ningú no hi arriba, ni ell surt a Internet |
| `127.0.0.1:3000` | Docker se salta `ufw`: si no es posa l'adreça, el port queda obert a tothom |
| Execució de codi, instal·lació de paquets i comunitat, apagades | Són les funcions que han donat més problemes |
| Registre tancat i `DEFAULT_USER_ROLE: pending` | Després del primer compte ningú més no s'hi pot registrar: els crea l'administrador. Si algú torna a obrir el registre, els comptes nous queden pendents |
| Galetes `secure` i `strict`, i un sol origen | Una altra web no pot actuar en nom de l'usuari |
| Versions escrites | `latest` canvia sense avisar. Aquestes són les del 24/12/2026: [reviseu-les](fallades.md) |

## Prova-ho

En una MV amb [Docker](https://diegogonzalez48.github.io/Docker-CE-Segur/), Nginx i el certificat del
[laboratori 2](labs/lab2-servidor.md):

```bash
cd exemples/l06-webui
umask 077
printf 'WEBUI_SECRET_KEY=%s\n' "$(openssl rand -base64 32)" > .env      # mai a Git
docker compose config -q                                                # revisa la sintaxi
```

Ollama no té sortida a Internet, així que el model es baixa abans amb un contenidor temporal que fa servir el mateix volum:

```bash
docker run -d --rm --name baixa -v ia-segura_models:/root/.ollama ollama/ollama:0.40.25
docker exec baixa ollama pull granite4.2:3b
docker stop baixa
docker compose up -d
```

!!! danger "🔒 Seguretat: el primer que arriba és l'administrador"
    El primer compte que es registra mana. Creeu-lo **abans** d'activar Nginx, des del mateix servidor o amb un túnel:
    `ssh -L 3000:127.0.0.1:3000 usuari@servidor`. Com que les galetes només viatgen per HTTPS, si el navegador no us deixa
    entrar per `http://localhost:3000`, creeu-hi el compte i entreu després per Nginx.

Després, la porta amb TLS:

```bash
sudo install -m 644 webui.conf /etc/nginx/conf.d/webui.conf      # canvieu-hi la xarxa del grup
sudo nginx -t && sudo systemctl reload nginx
```

??? example "webui.conf"
    ```nginx
    --8<-- "exemples/l06-webui/webui.conf"
    ```

**Estat de les proves (24/12/2026):** els contenidors s'han engegat de debò a Ubuntu 26.04, i s'ha comprovat que Ollama no té
cap port ni sortida a Internet, que la web només escolta a `127.0.0.1`, que el primer compte és l'administrador i que el
segon ja no es pot registrar. De Nginx se n'ha provat la configuració, però **no** la cadena sencera des d'un navegador:
assageu-la abans de classe.

## Comprovació

| Prova | Ha de passar |
| --- | --- |
| Des d'una altra màquina, `http://IP:3000` i `http://IP:11434` | No connecta |
| `https://ia.empresa.lab:8444`, intentar registrar un compte nou | No es pot: només els crea l'administrador |
| `docker compose exec webui env` | No surt cap clau que no hi hagi de ser |
| Un usuari normal busca on executar codi | No hi és |

## Privadesa: qui veu els xats?

L'administrador del servidor **pot arribar a llegir** els xats: són a la base de dades. Cal dir-ho als usuaris abans de
començar, decidir quant de temps es guarden i qui hi té accés. «És local» no vol dir «és secret».

## Comprova què has après

??? question "Per què no n'hi ha prou amb el tallafoc `ufw` per tancar el port 3000?"
    Perquè Docker escriu les seves regles i els ports publicats se les salten. Cal lligar-los a `127.0.0.1`.

??? question "Open WebUI té una fallada crítica avui i no podeu actualitzar fins demà. Què feu?"
    S'atura el servei (`docker compose stop`). Un xat aturat un dia és un inconvenient; un compte robat, un incident.
