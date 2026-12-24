# Laboratoris

<p class="revisio" data-revisio="2026-12-24" data-dies="90">Última revisió: <strong>24/12/2026</strong>. Aquest contingut caduca: comproveu-lo a la font oficial. <a href="https://github.com/diegogonzalez48/IA-Segura/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    Cinc laboratoris, 8 h en total, amb dades inventades i dins de la xarxa aïllada.

!!! warning "Sense provar"
    Cap laboratori, model ni ordre d'aquesta pàgina s'ha provat encara a l'aula. Feu-ho primer en una màquina
    virtual amb instantània i sense dades reals.

| Laboratori | Hores | Què es fa | Evidència |
| --- | --- | --- | --- |
| 1 Comparativa a cegues | 2 | Deu tasques d'ASIX a dues eines al núvol autoritzades i una de local; si no n'hi ha d'autoritzades, a tres models locals. Un company puntua sense saber de quina ve cada resposta. | Taula de puntuació i recomanació raonada |
| 2 Servidor d'IA bastionat | 2 | Ollama només a `127.0.0.1`, Nginx amb TLS i autenticació al davant, tallafocs i prova des d'una altra màquina. | Llista de comprovació i captura de la prova negativa |
| 3 El paquet fantasma | 1 | Revisar un guió generat que porta un paquet inexistent, una clau a dins i un `rm` perillós. | Guió corregit i motiu de cada canvi |
| 4 Regles contra IA | 2 | El detector de força bruta de Bash-Segur i un model local analitzen el mateix registre SSH. El registre conté un nom d'usuari que intenta donar ordres al model. | Encerts, falsos positius i conclusió |
| 5 El document que mana | 1 | Un document porta una instrucció amagada. Es mira si l'assistent local l'obeeix i quina mesura en redueix l'efecte. | Prova abans i després |

Al laboratori 4 convé que el registre sigui curt: el context per defecte d'Ollama és de 4.096 testimonis i la part que no hi cap no s'analitza.

## Comprovació mínima del laboratori 2

Esborrany per a Ubuntu, **pendent de provar**:

```bash
# 1. Desactivar les funcions de núvol: afegir al servei
#    [Service]
#    Environment="OLLAMA_NO_CLOUD=1"
sudo systemctl edit ollama
sudo systemctl restart ollama

# 2. Versió (0.35.0 o posterior) i port: ha de sortir 127.0.0.1:11434, mai 0.0.0.0
ollama --version
sudo ss -tlnp | grep 11434

# 3. Des d'una ALTRA màquina: ha de fallar
curl --max-time 5 http://IP_DEL_SERVIDOR:11434/api/tags
```

Si es fa amb Docker, `-p 11434:11434` publica el port a totes les interfícies. Cal escriure `-p 127.0.0.1:11434:11434` (vegeu la lliçó 6 de [Docker CE segur](https://diegogonzalez48.github.io/Docker-CE-Segur/)).
