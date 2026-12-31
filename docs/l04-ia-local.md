# L4 · IA local segura

<p class="revisio" data-revisio="2026-12-31" data-dies="30">Última revisió: <strong>31/12/2026</strong>. Aquest contingut caduca: comproveu-lo a la font oficial. <a href="https://github.com/diegogonzalez48/IA-Segura/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    Ollama és un **servei de xarxa** com qualsevol altre: té un port, un usuari, una versió i fallades. Per defecte no
    demana contrasenya a ningú. Les tres coses que has de demostrar són: **versió al dia, port tancat i núvol desactivat**.

## Instal·lar-lo sabent què baixes

La instal·lació ràpida oficial baixa un guió i l'executa com a administrador. És còmoda, però no veus què fa. Aquí es
baixa una versió concreta i se'n comprova el hash (Ubuntu 26.04, processador Intel o AMD de 64 bits):

```bash
git clone https://github.com/diegogonzalez48/IA-Segura.git ~/IA-Segura      # els fitxers del curs
v=0.40.25        # l'estable el 24/12/2026. Mireu quina és ara, i mai una d'anterior a la 0.35.0
mkdir -p ~/ollama && cd ~/ollama
curl -fLO "https://github.com/ollama/ollama/releases/download/v$v/ollama-linux-amd64.tar.zst"
curl -fLO "https://github.com/ollama/ollama/releases/download/v$v/sha256sum.txt"
sha256sum --check --ignore-missing sha256sum.txt      # ha de dir OK: si no, no continueu
sudo tar --zstd -xf ollama-linux-amd64.tar.zst -C /usr
```

??? info "Què demostra el hash i què no"
    Que el fitxer ha arribat sencer i és el que hi ha publicat. No demostra que el publicat sigui bo: el hash surt del
    mateix lloc que el fitxer.

Un usuari sense privilegis i el servei:

```bash
cd ~/IA-Segura
sudo useradd -r -s /bin/false -U -m -d /usr/share/ollama ollama
sudo install -m 644 exemples/lab2-servidor/ollama.service /etc/systemd/system/ollama.service
sudo install -D -m 644 exemples/lab2-servidor/ollama-segur.conf /etc/systemd/system/ollama.service.d/segur.conf
sudo systemctl daemon-reload
sudo systemctl enable --now ollama
```

=== "ollama.service"

    ```ini
    --8<-- "exemples/lab2-servidor/ollama.service"
    ```

=== "segur.conf"

    ```ini
    --8<-- "exemples/lab2-servidor/ollama-segur.conf"
    ```

## Demostrar que està tancat

```bash
exemples/lab2-servidor/comprova.sh servidor
```

```text
BÉ     Ollama 0.40.25 (mínim 0.35.0)
BÉ     El port 11434 només escolta a l'equip
BÉ     Funcions de núvol desactivades

Tot correcte.
```

I des d'**una altra màquina** ha de fallar, que és la prova que compta:

```bash
curl --max-time 5 http://IP_DEL_SERVIDOR:11434/api/tags      # ha de dir que no pot connectar
```

## Prova-ho: el primer model

```bash
ollama pull granite4.2:3b       # 2,2 GB: en una classe, millor que el docent el reparteixi (L5)
ollama run granite4.2:3b "Què fa l'ordre ss -tlnp? Respon en dues frases i en català."
ollama ps                       # quanta memòria ocupa i quin context té
```

**Què n'has d'esperar.** En una màquina de 4 nuclis sense gràfica, el 24/12/2026, aquest model va trigar entre 8 i 84
segons per resposta. I es va equivocar en coses bàsiques: va dir que amb permisos 640 el grup no pot llegir, i que en una
xarxa `/26` hi caben 64 equips. Un model petit serveix per aprendre a administrar i a desconfiar, no per aprendre xarxes.

!!! danger "🔒 Seguretat: els quatre errors que obren la porta"
    1. `OLLAMA_HOST=0.0.0.0` perquè «així funciona des de l'altre PC». Qualsevol de la xarxa el pot fer servir, esborrar-ne
       models i, si hi ha una fallada, anar més enllà. Es fa amb un servidor intermediari ([lab 2](labs/lab2-servidor.md)).
    2. Docker amb `-p 11434:11434`: publica el port a **totes** les interfícies i se salta `ufw`. Cal
       `-p 127.0.0.1:11434:11434`.
    3. Deixar-lo mesos sense actualitzar. Mira [Fallades greus](fallades.md) abans de cada laboratori.
    4. Pensar que `localhost` protegeix de tot: una web maliciosa oberta al teu navegador també parla amb `localhost`.
       No afegeixis orígens a `OLLAMA_ORIGINS` sense saber per què.

## Errors típics

| Símptoma | Causa | Què fer |
| --- | --- | --- |
| Va molt lent o l'equip s'encalla | El model no cap a la RAM lliure | `ollama ps`, tancar la MV o triar un model més petit |
| Només respon del final d'un text llarg | Amb menys de 24 GB de gràfica, el context per defecte és de [4.096 testimonis](https://docs.ollama.com/context-length) | Retallar el text, o pujar `num_ctx` si hi ha memòria |
| `address already in use` | Ja hi ha un Ollama engegat (l'aplicació d'escriptori o el servei) | `sudo ss -tlnp 'sport = :11434'` |
| El segon company espera | Per defecte atén una petició cada vegada per model | És normal: feu torns o un equip per grup |

## Actualitzar i desinstal·lar

Per actualitzar, esborreu primer les biblioteques antigues, com demana la
[documentació oficial](https://docs.ollama.com/linux), i repetiu la instal·lació. Els models es guarden a
`/usr/share/ollama/.ollama/models` i ocupen molts gigues: esborreu amb `ollama rm NOM` els que no feu servir.

## Comprova què has après

??? question "`ss` diu `*:11434`. És greu?"
    Sí: escolta a totes les interfícies. Cal corregir `OLLAMA_HOST` i tornar a provar des d'una altra màquina.

??? question "Has demostrat que el port és tancat amb `curl` des del mateix servidor. Val?"
    No. Des del mateix equip ha de respondre. La prova que compta és la de fora.
