import subprocess
import socket

def get_lan_status():
    """
    Verifica si hay una interfaz de red cableada activa (UP).
    """
    try:
        # Buscamos interfaces que empiecen por 'e' (enp..., eth...) y estén UP
        output = subprocess.check_output(["ip", "link", "show"], stderr=subprocess.DEVNULL).decode()
        for line in output.splitlines():
            # Si la línea contiene una interfaz de ethernet y tiene el flag LOWER_UP (cable conectado)
            if ("eth" in line or "enp" in line or "eno" in line) and "state UP" in line:
                return True
    except Exception:
        pass
    return False

def get_wifi_signal():
    try:
        output = subprocess.check_output(
            ["nmcli", "-t", "-f", "IN-USE,SIGNAL", "dev", "wifi"],
            stderr=subprocess.DEVNULL
        ).decode()

        for line in output.splitlines():
            if line.startswith("*"):
                # nmcli devuelve algo como '*:70', dividimos por ':'
                return int(line.split(":")[1])
    except Exception:
        pass
    return None

def has_internet(timeout=1):
    try:
        # Conexión rápida a los DNS de Google para verificar salida real
        socket.create_connection(("8.8.8.8", 53), timeout=timeout)
        return True
    except OSError:
        return False

def wifi_icon_from_signal(signal):
    if signal is None:
        return "signal_wifi_off"
    if signal < 25:
        return "network_wifi_1_bar"
    if signal < 50:
        return "network_wifi_2_bar"
    if signal < 75:
        return "network_wifi"
    return "signal_wifi_4_bar" # O 'signal_wifi_4_bar' dependiendo de tu fuente

def wifi_status():
    # 1. Prioridad: ¿Estamos por LAN?
    lan_active = get_lan_status()
    
    # 2. Obtener señal Wi-Fi
    wifi_signal = get_wifi_signal()

    # 3. Determinar el icono base
    if lan_active:
        icon = "lan"
    elif wifi_signal is not None:
        icon = wifi_icon_from_signal(wifi_signal)
    else:
        return "wifi_off"

    # 4. Verificar si realmente hay internet (independientemente de la interfaz)
    if not has_internet():
        return "lan_check" if lan_active else "wifi_find_replace" 
        # Nota: 'wifi_find_replace' o 'signal_wifi_bad' son buenos iconos de error

    return icon
