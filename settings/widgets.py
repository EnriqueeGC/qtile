# from qtile_extras import widget
from libqtile import qtile, widget
from libqtile.lazy import lazy
from Xlib import X, display
import subprocess
import psutil
import socket

from .theme import colors

from widgets.wifi import wifi_status
from widgets.battery import battery_status, show_battery_notif
from widgets.bluetooth import get_bt_status
# Get the icons at https://www.nerdfonts.com/cheat-sheet (you need a Nerd Font)

def is_caps_on():
    try:
        xset_output = subprocess.check_output("xset q", shell=True).decode()
        return "Caps Lock:   on" in xset_output
    except Exception:
        return False

def execute_script():
    qtile.cmd_spawn("/home/enrique/.config/scripts/Power/power_menu.sh")

def base(fg='text', bg='#00000080'): 
    return {
        'foreground': colors[fg],
        # 'background': '#00000000'
    }

def separator():
    return widget.Sep(**base(), linewidth=0, padding=5)

def icon(fg='text', bg='#00000080', fontsize=16, text="?"):
    return widget.TextBox(
        **base(fg, bg),
        fontsize=fontsize,
        text=text,
        padding=3
    )

def powerline(fg="light", bg="dark"):
    return widget.TextBox(
        **base(fg, bg),
        text="", # Icon: nf-oct-triangle_left
        fontsize=37,
        padding=-0
    )

def center_clock():
    return widget.Clock(
        format="%b %d %I:%M %p",
        font="UbuntuMono Nerd Font Bold",
        fontsize=18,
        foreground=colors['light'],
        padding=8,
    )
    
def workspaces(): 
    return [
        separator(),
        widget.GroupBox(
            # background="#00000000",
            **base(fg='light'),
            font='Symbols Nerd Font',
            fontsize=20,
            margin_y=3,
            margin_x=0,
            padding_y=8,
            padding_x=5,
            borderwidth=1,
            active=colors['active'],
            inactive= '#C4C7CC', # '#00000066',# '#6C757D',
            rounded=False,
            highlight_method='block',
            urgent_alert_method='block',
            urgent_border=colors['urgent'],
            this_current_screen_border='#6C757D',# colors['focus'],
            this_screen_border=colors['grey'],
            other_current_screen_border=colors['dark'],
            other_screen_border=colors['dark'],
            disable_drag=True
        ),
        separator()
    ]

primary_widgets = [
    #separator(),
    widget.TextBox(
        text=' 󰣇 ', 
        font='UbuntuMono Nerd Font',
        fontsize=30,
        margin_y=3,
        margin_x=0,
        padding_y=8,
        padding_x=5,
        borderwidth=2,
        foreground = '#159acb',
        mouse_callbacks={
            "Button1": execute_script
            #"Button1": lazy.spawn("notify-send 'Test Click'")
        },
    ),

    *workspaces(),

    separator(),

    widget.Spacer(expand=True),
    
    center_clock(),
    
    widget.Spacer(expand=True),

    widget.CurrentLayout(
        font='UbuntuMono Nerd Font Bold',
        padding=5,
        foreground= '#ffffff', # colors['focus'],#'#1ba2e6',
        # background='#00000000'
    ),

    separator(),

    icon(bg="dark", fg='light', text=' '), # Icon: nf-fa-download
    
    widget.CheckUpdates(
        font='UbuntuMono Nerd Font Bold',
        # background=colors['dark'],
        colour_have_updates=colors['focus'],
        colour_no_updates=colors['light'],
        no_update_string='0',
        display_format='{updates}',
        update_interval=1800,
        custom_command='checkupdates',
    ),
    separator(),
    
    widget.CPU(
        format='󰻠 {load_percent:.0f}%',
        update_interval=1.0,  # Intervalo de actualización en segundos
        foreground=colors['light']
    ),

    widget.Memory(
        # formato en porcentaje
        format='   {MemPercent:.0f}%',
        measure_mem='G',  # Mostrar en MB
        update_interval=1.0,  # Intervalo de actualización en segundos
        foreground=colors['light']
    ),
    separator(),

    widget.Volume(
        #background=colors['dark'],
        foreground=colors['light'],
        limit_max_volume=True,
        emoji=False,
        fmt='󰕾 {} ',
        step=2,
        mouse_callbacks={
            'Button3': lazy.spawn('pavucontrol')
        },
    ),

    widget.KeyboardLayout(
        configured_keyboards=["us", "es"],
        font='UbuntuMono Nerd Font Bold',
        display_map={ 
                    "us": "us",
                    "es": "es", 
                    },
        fmt="{}",
    ),
    
    widget.GenPollText(
        update_interval=0.1,
        markup=True,
        func=lambda: '<span color="#ff0000">󰁢 </span>' if is_caps_on() else '<span color="#000000"></span>',
        fontsize=15,
        padding=1,
    ), 
    separator(),

    # widget.GenPollText(
    #     func=get_bt_status,
    #     font='Material Symbols Outlined',
    #     fontsize=16,
    #     update_interval=2, # Actualiza cada 2 segundos
    #     mouse_callbacks={
    #         'Button1': lazy.spawn('blueman-manager'),
    #         'Button3': lazy.spawn('notify-send -t 3000 "Info del Sistema" "Bluetooth Manager"')
    #     },
    # ),

    # widget.GenPollText(
    #     font='Material Symbols Outlined',
    #     update_interval=5,
    #     func=wifi_status,
    #     fontsize=16,
    # ),

    # widget.GenPollText(
    #     font='Material Symbols Outlined',
    #     func=battery_status,
    #     update_interval=10,
    #     fontsize=20,
    #     weight=100,
    #     markup=True,
    #     mouse_callbacks={
    #         'Button3': lazy.function(lambda qtile: show_battery_notif()),
    #     },
    # ),

    widget.Systray(
        icon_size=20,
        # background='#0000001A',
    ),

]

secondary_widgets = [
    *workspaces(),

    widget.WindowName(**base(fg='focus'), fontsize=16, padding=5),

    separator(),

    powerline('color1', 'dark'),

    widget.CurrentLayout(**base(bg='color1'), scale=0.65),

    widget.CurrentLayout(**base(bg='color1'), padding=5),

    powerline('color2', 'color1'),

    icon(bg="color2", fontsize=20, text='󰃰 '), # Icon: nf-mdi-calendar_clock
    widget.Clock(**base(bg='color2'), format='%d/%m/%Y - %H:%M '),

    powerline('dark', 'color2'),
]

widget_defaults = {
    'font': 'UbuntuMono Nerd Font',
    'fontsize': 17,
    'padding': 1,
}
extension_defaults = widget_defaults.copy()
