# Lab 2 · Servidor d'IA bastionat

<p class="revisio" data-revisio="2026-12-24" data-dies="30">Última revisió: <strong>24/12/2026</strong>. Aquest contingut caduca: comproveu-lo a la font oficial. <a href="https://github.com/diegogonzalez48/IA-Segura/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    Muntareu un servidor d'IA per al grup com qualsevol altre servei: Ollama tancat a l'equip, Nginx al davant amb TLS,
    contrasenya, límits i una **llista blanca** del que es pot demanar. L'evidència no és que funcioni, sinó que **el que ha de fallar falla**.

**Temps:** 2 h · **Grup:** 2 o 3 persones · **Abans:** [L4](../l04-ia-local.md) · **Mòduls:** 0375, 0378, C037

| Fase | Temps |
| --- | --- |
| Certificat i usuaris | 25 min |
| Nginx | 25 min |
| Tallafoc | 15 min |
| Comprovació des del client | 30 min |
| Informe | 25 min |

<figure markdown="span">
  [![El client entra per Nginx al port 8443 i només Nginx arriba a Ollama; l'accés directe al port 11434 falla](../assets/images/servidor-bastionat.svg){ width="800" loading=lazy }](../assets/images/servidor-bastionat.svg)
  <figcaption>El que muntareu, i el que heu de demostrar que no funciona.</figcaption>
</figure>

## Què necessiteu

- **Servidor:** MV amb Ubuntu 26.04, 8 GB de RAM i Ollama instal·lat com a la L4. Feu-ne una instantània.
- **Client:** una altra MV a la mateixa xarxa aïllada. Aquí, 192.168.150.0/24.
- Només dades inventades.

## 1. Certificat i usuaris

Al servidor, dins de la carpeta del curs (`~/IA-Segura`):

```bash
sudo apt install nginx
sudo install -d -m 750 -g www-data /etc/nginx/ia
sudo openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:prime256v1 -nodes -days 90 \
  -subj "/CN=ia.empresa.lab" -addext "subjectAltName=DNS:ia.empresa.lab" \
  -keyout /etc/nginx/ia/ia.key -out /etc/nginx/ia/ia.crt
sudo chmod 600 /etc/nginx/ia/ia.key

# La contrasenya es demana dues vegades i només se'n desa el resum
printf 'grup1:%s\n' "$(openssl passwd -6)" | sudo tee /etc/nginx/ia/usuaris > /dev/null
sudo chown root:www-data /etc/nginx/ia/usuaris
sudo chmod 640 /etc/nginx/ia/usuaris
```

El certificat és autosignat: val per al laboratori perquè el donareu al client **a mà**. En una empresa el signa la seva CA.

## 2. Nginx

Llegiu el fitxer sencer abans de copiar-lo, i canvieu-hi la xarxa del grup:

```nginx
--8<-- "exemples/lab2-servidor/ia-segura.conf"
```

```bash
sudo install -m 644 exemples/lab2-servidor/ia-segura.conf /etc/nginx/conf.d/
sudo rm -f /etc/nginx/sites-enabled/default      # la pàgina de mostra no cal
sudo nginx -t && sudo systemctl reload nginx
exemples/lab2-servidor/comprova.sh servidor
```

??? question "Per què una llista blanca i no bloquejar només `/api/delete`?"
    Perquè la propera versió d'Ollama pot afegir una adreça perillosa que no coneixeu. Amb llista blanca, el que és nou
    queda tancat sol.

## 3. Tallafoc

```bash
sudo ufw allow from 192.168.150.0/24 to any port 22 proto tcp      # abans que res, no quedar-se fora
sudo ufw allow from 192.168.150.0/24 to any port 8443 proto tcp
sudo ufw enable
sudo ufw status verbose
```

El port 11434 **no** s'obre: ja escolta només a l'equip.

## 4. Comprovació des del client

Copieu `ia.crt` i `comprova.sh` al client (el certificat és públic; la clau `ia.key` **no surt mai** del servidor) i afegiu
el nom a `/etc/hosts`:

```bash
echo '192.168.150.10 ia.empresa.lab' | sudo tee -a /etc/hosts      # la IP del vostre servidor
./comprova.sh client ia.empresa.lab:8443 ia.crt grup1
```

```text
BÉ     Ollama no és accessible directament (000)
BÉ     Sense contrasenya no s'entra (401)
BÉ     Sense el certificat bo, el client no es connecta (000)
BÉ     Amb contrasenya es veuen els models (200)
BÉ     No es poden baixar models (403)
BÉ     No es poden esborrar models (403)

Tot correcte.
```

I ara, una pregunta de debò (curl demana la contrasenya, i així no queda a l'historial):

```bash
curl --cacert ia.crt -u grup1 https://ia.empresa.lab:8443/api/chat \
  -d '{"model":"granite4.2:3b","stream":false,"messages":[{"role":"user","content":"Què és el TLS? En una frase."}]}'
```

## 5. Trenqueu-ho i arregleu-ho

Amb instantània feta, canvieu `OLLAMA_HOST` a `0.0.0.0:11434` a `segur.conf`, feu `sudo systemctl daemon-reload` i
`sudo systemctl restart ollama`, i repetiu les dues comprovacions. Què canvia? Us salva el tallafoc? Deixeu-ho com estava i
**torneu a comprovar-ho**.

## Evidència

- [ ] Sortida de `comprova.sh servidor` i de `comprova.sh client`, amb data.
- [ ] Què ha passat al punt 5 i quina capa ha aturat l'accés.
- [ ] Taula de bastionatge: mesura, amenaça que evita i com s'ha provat.
- [ ] Un risc que **continua** obert i qui l'hauria d'acceptar.
- [ ] [Declaració d'ús d'IA](../plantilles.md#declaracio-dus-dia), si n'heu fet servir.

## Errors típics

| Símptoma | Causa |
| --- | --- |
| `403` amb la contrasenya bona | La xarxa del client no és a `allow` |
| `504` al cap d'una estona | El model triga més que `proxy_read_timeout` |
| `429` | Massa peticions seguides: és el límit, i funciona |
| `000` al client amb certificat | El nom no coincideix amb el certificat, o falta la línia a `/etc/hosts` |

??? note "Què s'ha provat i què no (24/12/2026)"
    - **Provat** amb Ubuntu 26.04 i Ollama de debò: el servei, el fitxer `segur.conf` i `comprova.sh servidor`.
    - **Provat** amb Nginx de debò i un Ollama de mentida: contrasenya, certificat, llista blanca, mida màxima i límit de
      peticions.
    - **No provat:** les dues MV amb `ufw`, i el laboratori sencer amb alumnat.
