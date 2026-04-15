#!/bin/bash

# Ejecutamos la lógica en un subshell de fondo para liberar el teclado inmediatamente
{
    # Reducimos el sleep al mínimo necesario o lo eliminamos
    # 0.05 es casi imperceptible pero suele bastar para X11
    sleep 0.05 

    # xset q es pesado. Una alternativa más rápida es usar 'xkbswitch' o 'numlockx' 
    # si están disponibles, pero optimizando el grep ya ganamos tiempo.
    if xset q | grep -q "Caps Lock:\s*on"; then
        avizo-client --image-path "/home/enrique/.config/qtile/icons/caps_on.png" 100
    else
        avizo-client --image-path "/home/enrique/.config/qtile/icons/caps_off.png" 1
    fi
} &
