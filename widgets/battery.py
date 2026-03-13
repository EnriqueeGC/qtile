import os
import subprocess

# --- Lógica de obtención de datos ---

def get_battery_percent():
    try:
        with open("/sys/class/power_supply/BAT0/capacity") as f:
            return int(f.read().strip())
    except Exception:
        return None

def get_raw_status():
    try:
        with open("/sys/class/power_supply/BAT0/status") as f:
            return f.read().strip()
    except Exception:
        return "Unknown"

# --- Lógica de Iconos ---

def battery_icon(percent, status):
    if percent is None:
        return "battery_android_question"
    if status == "Charging":
        return "battery_android_frame_bolt"
    if status == "Not charging" or status == "Full":
        return "battery_android_frame_shield"
    if percent <= 20:
        return "battery_android_alert"
    return "battery_android_frame_5"

# --- Función Principal para Qtile ---

def battery_status():
    percent = get_battery_percent()
    status = get_raw_status()
    
    icon = battery_icon(percent, status)
    
    if percent is None:
        return f"{icon}  --"
    
    # Devolvemos un string plano: Icono + Espacio + Porcentaje
    # Usamos un espacio simple o un espacio de ancho fijo si es necesario
    return f"{icon} {percent}%"

def show_battery_notif():
    percent = get_battery_percent()
    status = get_raw_status()
    
    if percent is None:
        msg = "No se pudo detectar la batería."
        title = "Error de Sistema"
    else:
        estado_dict = {"Charging": "Cargando", "Discharging": "Descargando", "Full": "Cargada", "Not charging": "Protegido"}
        estado = estado_dict.get(status, status)
        msg = f"Nivel: {percent}%\nEstado: {estado}"
        title = "Estado de la Batería"

    subprocess.run(['notify-send', '-t', '3000', title, msg])
