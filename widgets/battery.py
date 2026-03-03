import os
from libqtile import widget
import subprocess

def show_battery_notif():
    percent = get_battery_percent()
    charging = is_charging()
    
    if percent is None:
        msg = "No se pudo detectar la batería."
        title = "Error de Sistema"
    else:
        estado = "Cargando" if charging else "Descargando"
        msg = f"Nivel: {percent}%\nEstado: {estado}"
        title = "Estado de la Batería"

    # Lanzar la notificación de Dunst
    # Usamos -t 3000 para que dure 3 segundos, igual que tus otros widgets
    subprocess.run(['notify-send', '-t', '3000', title, msg])
    
def get_battery_percent():
    try:
        with open("/sys/class/power_supply/BAT0/capacity") as f:
            return int(f.read().strip())
    except Exception:
        return None

def is_charging():
    try:
        with open("/sys/class/power_supply/BAT0/status") as f:
            return f.read().strip() == "Charging"
    except Exception:
        return False
    
def battery_icon(percent, charging):
    if percent is None:
        return "battery_android_question"

    if charging:
        if percent <= 20:
            return "battery_android_frame_2"
        elif percent <= 40:
            return "battery_android_frame_4"
        elif percent <= 75:
            return "battery_android_frame_6"
        else:
            return "battery_android_frame_full"
    else:
        if percent <= 20:
            return "battery_android_frame_2"
        elif percent <= 40:
            return "battery_android_frame_4"
        elif percent <= 80:
            return "battery_android_frame_6"
        else:
            return "battery_android_frame_full"
        
def battery_color(percent, charging):
    if charging:
        return "#50fa7b"  # verde

    if percent is not None and percent <= 20:
        return "#ff5555"  # rojo

    return "#ffffff"      # blanco

def battery_status():
    percent = get_battery_percent()
    charging = is_charging()
    icon = battery_icon(percent, charging)
    color = battery_color(percent, charging)
    return f'<span foreground="{color}">{icon}</span>'
