#!/bin/bash

# systray battery icon
cbatticon -u 5 &
# systray volume
volumeicon &
# xprofile
picom &
nm-applet &
udiskie -t &
# Bluetooth
blueman-applet &
# Billo
brightnessctl set 10

# polkit-autentication
/usr/lib/polkit-gnome/polkit-gnome-authentication-agent-1 &

#Wallpaper
#feh --bg-scale ~/.config/wallpapers/one_punch_man_purple_wallpaper.jpg
feh --bg-scale ~/Downloads/486385-1920x1080-desktop-full-hd-blade-runner-2049-wallpaper-image.jpg 

# Screen Saver 
xset s 3600 3600
xset dpms 3600 3600 3600
