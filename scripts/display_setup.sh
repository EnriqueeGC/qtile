#!/bin/bash
# script: ~/.config/qtile/display_setup.sh
if xrandr | grep "HDMI-1 connected"; then
    xrandr --output eDP-1 --off --output HDMI-1 --mode 1920x1080 --rate 100
else
    xrandr --output eDP-1 --auto
fi
