#!/bin/bash

# systray battery icon
cbatticon -u 5 &
# systray volume
# volumeicon &
# xprofile
# pasystray &
picom &
# nm-applet &
# Disks
udiskie -t &
# Bluetooth
# blueman-applet &
# Billo
brightnessctl set 10

# Notificaciones 
dunst &

# polkit-autentication
/usr/lib/polkit-gnome/polkit-gnome-authentication-agent-1 &

#Wallpaper
#feh --bg-scale ~/.config/wallpapers/one_punch_man_purple_wallpaper.jpg
#feh --bg-scale Pictures/Evening_Forests_Mountains_Firewatch_Campo_Santo_549147_1920x1080.jpg 
feh --bg-scale ~/.config/wallpapers/2.png

# Screen Saver 
xset s 3600 3600
xset dpms 3600 3600 3600
