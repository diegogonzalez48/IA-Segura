#!/bin/bash
# GUIÓ INSEGUR A PROPÒSIT, com el podria escriure una IA. És per llegir-lo, no per executar-lo.
echo "Aquest guió s'ha de revisar, no executar." >&2; exit 1

# Arxiva els registres d'una aplicació i els envia al servidor de còpies
pip install empresalab-parser-registres --break-system-packages

CLAU_API="clau-inventada-que-no-serveix-1234"
DIR=$1
DESTI=/tmp/copia.tar.gz

tar --comprova-espai -czf $DESTI $DIR
curl -k -H "Authorization: Bearer $CLAU_API" -F "fitxer=@$DESTI" https://copies.empresa.lab/puja
rm -rf "${DIR:?}"/*
chmod 777 $DIR
echo "Còpia feta"
