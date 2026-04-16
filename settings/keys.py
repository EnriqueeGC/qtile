from libqtile.config import Key
from libqtile.lazy import lazy
import os

mod = "mod4"
mod1 = "mod1"

keys = [Key(key[0], key[1], *key[2:]) for key in [
    ([mod], "j", lazy.layout.down()),
    ([mod], "k", lazy.layout.up()),
    ([mod], "h", lazy.layout.left()),
    ([mod], "l", lazy.layout.right()),

    ([mod, "shift"], "l", lazy.layout.grow()),
    ([mod, "shift"], "h", lazy.layout.shrink()),

    ([mod, "shift"], "f", lazy.window.toggle_floating()),

    ([mod, "shift"], "j", lazy.layout.shuffle_down()),
    ([mod, "shift"], "k", lazy.layout.shuffle_up()),

    ([mod], "Tab", lazy.next_layout()),
    ([mod, "shift"], "Tab", lazy.prev_layout()),

    ([mod], "w", lazy.window.kill()),

    ([mod], "period", lazy.next_screen()),
    ([mod], "comma", lazy.prev_screen()),
    ([mod1], "Tab", lazy.group.next_window()),

    ([mod, "control"], "r", lazy.restart()),

    ([mod, "control"], "q", lazy.shutdown()),
    ([mod], "r", lazy.spawncmd()),

    ([mod], "m", lazy.spawn("rofi -show drun")),

    ([mod, "shift"], "m", lazy.spawn("rofi -show")),

    ([mod], "b", lazy.spawn("firefox")),

    ([mod], "e", lazy.spawn("thunar")),

    ([mod], "Return", lazy.spawn("kitty")),
    ([mod], 't', lazy.spawn("warp-terminal")),

    ([mod, "shift"], "r", lazy.spawn("redshift -x")),

    ([mod], "s", lazy.spawn("flameshot gui -d 2000")),
    ([mod, "shift"], "s", lazy.spawn("flameshot gui")),

    ([mod], "space", lazy.spawn("/home/enrique/.config/scripts/toggle_keyboard_layout.sh")),

    ([mod], "p", lazy.spawn("/home/enrique/.config/scripts/Power/power_menu.sh")),

    ([], "XF86AudioLowerVolume", lazy.spawn("volumectl -u down")),
    ([], "XF86AudioRaiseVolume", lazy.spawn("volumectl -u up")),
    ([], "XF86AudioMute", lazy.spawn("volumectl -u toggle-mute")),

    (
        ["mod4"],
        "Page_Up",
        lazy.spawn("pactl set-sink-volume @DEFAULT_SINK@ +5%"),
    ),

    (
        ["mod4"],
        "Page_Down",
        lazy.spawn("pactl set-sink-volume @DEFAULT_SINK@ -5%"),
    ),

    ([], "XF86AudioPlay", lazy.spawn("playerctl play-pause")),
    ([], "XF86AudioNext", lazy.spawn("playerctl next")),
    ([], "XF86AudioPrev", lazy.spawn("playerctl previous")),

    ([], "XF86MonBrightnessUp", lazy.spawn("brightnessctl set +10%")),
    ([], "XF86MonBrightnessDown", lazy.spawn("bash -c 'current=$(brightnessctl g); if [ $current -le 10 ]; then brightnessctl set 10; else brightnessctl set 9%-; fi'")),
]]
