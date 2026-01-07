#!/bin/bash

# Creamos un "tubo" (pipe) temporal si no existe
pipe="/tmp/xob_pipe"
if [ ! -p "$pipe" ]; then
    mkfifo "$pipe"
fi

# Iniciamos xob escuchando ese tubo
# Si ya está corriendo, no hacemos nada, si no, lo lanzamos.
# El 'tail -f' mantiene el tubo abierto.
tail -f "$pipe" | xob &

# Escuchamos los eventos de audio
pactl subscribe | grep --line-buffered "Event 'change' on sink" | while read -r line; do
    
    # Obtener volumen y mute
    vol=$(pactl get-sink-volume @DEFAULT_SINK@ | grep -Po '[0-9]{1,3}(?=%)' | head -1)
    mute=$(pactl get-sink-mute @DEFAULT_SINK@ | grep -o "yes")

    if [ "$mute" == "yes" ]; then
        # Si está muteado, enviamos el valor seguido de '!' (sintaxis de xob para modo alternativo/gris)
        echo "$vol!" > "$pipe"
    else
        # Si no, enviamos solo el número
        echo "$vol" > "$pipe"
    fi
done
