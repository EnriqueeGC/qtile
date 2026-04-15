from libqtile import hook

from settings.keys import mod, keys
from settings.groups import groups
from settings.layouts import layouts, floating_layout
from settings.widgets import widget_defaults, extension_defaults
from settings.screens import screens
from settings.mouse import mouse
from settings.path import qtile_path

from os import path
import subprocess

# @hook.subscribe.client_focus
# @hook.subscribe.startup_complete
# @hook.subscribe.focus_change
#
# @hook.subscribe.client_focus
# def raise_window(window):
#     """
#     Cuando una ventana recibe el foco (por click o teclado),
#     la traemos al frente visualmente.
#     """
#     window.cmd_bring_to_front()

@hook.subscribe.startup_once
def autostart():
    subprocess.call([path.join(qtile_path, 'autostart.sh')])

main = None
dgroups_key_binder = None
dgroups_app_rules = []

bring_front_click = False 
follow_mouse_focus = False
cursor_warp = True

auto_fullscreen = True

# floating windows
# floats_kept_above = False

focus_on_window_activation = 'urgent'
wmname = 'LG3D'
