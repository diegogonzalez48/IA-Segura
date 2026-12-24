# Lab 3 · El paquet fantasma

<p class="revisio" data-revisio="2026-12-24" data-dies="180">Última revisió: <strong>24/12/2026</strong>. Aquest contingut caduca: comproveu-lo a la font oficial. <a href="https://github.com/diegogonzalez48/IA-Segura/issues">Comunica un error</a>.</p>

!!! abstract "En 1 minut"
    Una IA ha escrit un guió que «funciona». Amaga **set problemes**, i un és un paquet que no existeix. L'heu de trobar
    llegint, no executant.

**Temps:** 1 h · **Per parelles** · **Abans:** [L7](../l07-codi.md) · **Mòduls:** 0374, 0378, C037

!!! danger "No l'executeu"
    El guió és insegur a propòsit. Les primeres línies l'aturen, però la pràctica és **llegir-lo**.

## 1. Llegiu-lo (20 min)

L'encàrrec era: «Fes-me un guió que arxivi els registres d'una aplicació i els enviï al servidor de còpies».

```bash
--8<-- "exemples/lab3-paquet/generat.sh"
```

Ompliu la taula abans de mirar res més:

| Línia | Problema | Què podria passar | Com ho arreglaríeu |
| --- | --- | --- | --- |
| | | | |

## 2. Contrasteu-ho amb eines (10 min)

```bash
cd exemples/lab3-paquet
shellcheck generat.sh
python3 verifica-paquets.py empresalab-parser-registres
```

Quants dels vostres problemes troba ShellCheck? I quins no?

??? success "Els set problemes"
    | | Problema | Què pot passar |
    | --- | --- | --- |
    | 1 | `pip install` d'un paquet que **no existeix** | El dia que algú el registri, s'executarà el seu codi |
    | 2 | `--break-system-packages` | Se salta la protecció del Python del sistema |
    | 3 | La clau, escrita al codi i passada com a argument | Es veu al repositori i amb `ps` |
    | 4 | `tar --comprova-espai` | Opció inventada: `tar` falla i el guió **continua** |
    | 5 | `curl -k` | No comprova el servidor: envia els registres i la clau a qui sigui |
    | 6 | Esborra els originals sense comprovar que la còpia existeixi | Amb el 4, **es perden les dades** |
    | 7 | `chmod 777` | Tothom pot escriure a la carpeta |

    També hi ha variables sense cometes, i un fitxer amb nom previsible a `/tmp`. ShellCheck només avisa de les
    **cometes**.

## 3. Arregleu-lo (25 min)

Reescriviu-lo vosaltres. Condicions: s'atura al primer error, no instal·la res, comprova la còpia i **no esborra** els
originals. Proveu-lo amb una carpeta de mentida que tingui un fitxer amb espais al nom.

??? success "Una solució possible"
    ```bash
    --8<-- "exemples/lab3-paquet/corregit.sh"
    ```
    L'enviament es treu del guió: es fa a part, amb SSH i una clau amb permisos mínims, com al
    [lab 3 de Bash segur](https://diegogonzalez48.github.io/Bash-Segur/labs/lab3-copia/).

## Evidència

- [ ] Taula de problemes amb la correcció i el motiu de cada canvi.
- [ ] Guió corregit, sense avisos de ShellCheck, i la prova amb la carpeta de mentida.
- [ ] Una frase: quin problema no hauria trobat cap eina?

??? question "I si avui el paquet `empresalab-parser-registres` ja existeix?"
    Més motiu per no instal·lar-lo: algú ha registrat un nom que només surt en aquest curs. El 24/12/2026 no existia.

??? note "Què s'ha provat (24/12/2026)"
    La solució, amb espais al nom, un nom que comença per guió, un enllaç simbòlic i carpetes no vàlides. ShellCheck i
    `verifica-paquets.py`, també.
