from libqtile import qtile
from qtile_extras import widget
from qtile_extras.widget.decorations import RectDecoration
from libqtile.lazy import lazy
import subprocess

from .theme import colors

from widgets.wifi import wifi_status
from widgets.bluetooth import get_bt_status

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
        text="",
        fontsize=37,
        padding=-0
    )

def center_clock():
    return widget.Clock(
        format=" %b %d %I:%M %p ",
        font="UbuntuMono Nerd Font Bold",
        fontsize=18,
        foreground=colors['light'],
        padding=8,
        **decoration_group(),
    )

def workspaces():
    return [
        separator(),
        widget.GroupBox(
            **base(fg='light'),
            font='Symbols Nerd Font',
            fontsize=20,
            margin=5,
            padding=8,
            borderwidth=1,
            active=colors['active'],
            inactive= '#C4C7CC',
            rounded=False,
            highlight_method='block',
            urgent_alert_method='block',
            urgent_border=colors['urgent'],
            this_current_screen_border='#6C757D',
            this_screen_border=colors['grey'],
            other_current_screen_border=colors['dark'],
            other_screen_border=colors['dark'],
            disable_drag=True,
            **decoration_group(),
        ),
        separator()
    ]

def decoration_group(**extra):
    base = dict(
        colour='#29303d',
        radius=10,
        filled=True,
        padding_x=3,
        clip=True,
    )

    base.update(extra)

    return {'decorations': [RectDecoration(**base)]}

primary_widgets = [
    widget.TextBox(
        text='󰣇 ',
        font='UbuntuMono Nerd Font',
        fontsize=30,
        margin_y=3,
        margin_x=0,
        padding_y=8,
        padding=15,
        borderwidth=2,
        foreground = '#159acb',
        **decoration_group(),
        mouse_callbacks={
            "Button1": execute_script
        },
    ),

    *workspaces(),

    separator(),

    widget.Spacer(expand=True),

    center_clock(),

    widget.Spacer(expand=True),

    widget.CurrentLayout(
        font='UbuntuMono Nerd Font Bold',
        padding=15,
        foreground= '#ffffff',
        **decoration_group(),
    ),

    separator(),

    widget.CheckUpdates(
        font='UbuntuMono Nerd Font Bold',
        colour_have_updates='#FF3B5C',
        colour_no_updates=colors['light'],
        no_update_string='󰇚 0',
        display_format='󰇚 {updates}',
        update_interval=1800,
        custom_command='checkupdates',
        padding=12,
        **decoration_group()
    ),
    separator(),

    widget.CPU(
        font='UbuntuMono Nerd Font Bold',
        format='CPU {load_percent:.0f}%',
        update_interval=1.0,
        foreground=colors['light'],
        padding=15,
        fontsize=16,
        **decoration_group(),
    ),

    widget.Memory(
        font='UbuntuMono Nerd Font Bold',
        format='RAM {MemPercent:.0f}%',
        measure_mem='G',
        update_interval=1.0,
        foreground='#E6F1FF',
        fontsize=16,
        padding=15,
        **decoration_group(),
    ),
    separator(),

    widget.Volume(
        foreground=colors['light'],
        limit_max_volume=True,
        emoji=False,
        fmt='󰕾 {}',
        step=2,
        padding=12,
        **decoration_group(),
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
        padding=12,
        **decoration_group(),
    ),

    widget.GenPollText(
        update_interval=0.1,
        markup=True,
        func=lambda:'<span color="#ff0000">󰁢 </span>' if is_caps_on() else '<span color="#000000"></span>',
        fontsize=15,
        padding=1,
    ),

    widget.GenPollText(
        func=get_bt_status,
        font='Material Symbols Outlined',
        fontsize=16,
        padding=5,
        update_interval=2,
        mouse_callbacks={
        'Button1': lazy.spawn('blueman-manager'),
        'Button3': lazy.spawn('notify-send -t 3000 "Info del Sistema" "Bluetooth Manager"')
        },
            **decoration_group(group=True),
    ),

    widget.GenPollText(
        font='Material Symbols Outlined',
        update_interval=5,
        func=wifi_status,
        fontsize=16,
        padding=5,
            **decoration_group(group=True),
    ),

    widget.StatusNotifier(
        padding=5,
        **decoration_group(group=True),
    ),

    widget.UPowerWidget(
        battery_name="BAT0",
        border_charge_colour='#50fa7b',
        border_critical_colour='#ff5555',
        fill_critical='#ff5555',
        fill_low='#ff5555',
        margin=13,
        **decoration_group(),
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

    icon(bg="color2", fontsize=20, text='󰃰 '),
    widget.Clock(**base(bg='color2'), format='%d/%m/%Y - %H:%M '),

    powerline('dark', 'color2'),
]

widget_defaults = {
    'font': 'UbuntuMono Nerd Font',
    'fontsize': 17,
    'padding': 1,
}
extension_defaults = widget_defaults.copy()
