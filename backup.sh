#!/bin/bash


ORIGEN="/home/usuario/Seguridad"

DESTINO="/mnt/disco_backup/Backups_Seguridad"

# Fecha actual 
FECHA=$(date +%Y-%m-%d)

# Carpeta final de hoy
CARPETA_HOY="$DESTINO/$FECHA"

# Carpeta "Latest" (última copia) para comparar
ULTIMA_COPIA="$DESTINO/latest"



# Crear el directorio de destino si no existe
mkdir -p "$DESTINO"


if [ -d "$ULTIMA_COPIA" ]; then
    # Si existe una copia previa, hacemos incremental basada en ella
    rsync -av --link-dest="$ULTIMA_COPIA" "$ORIGEN/" "$CARPETA_HOY"
else
    # Si es la primera vez, hacemos copia completa normal
    rsync -av "$ORIGEN/" "$CARPETA_HOY"
fi

# Actualizar el enlace simbólico "latest" para que apunte a la copia de hoy
# Esto servirá de base para la copia de mañana
rm -rf "$ULTIMA_COPIA"
ln -s "$CARPETA_HOY" "$ULTIMA_COPIA"

echo "Backup de $FECHA completado."
