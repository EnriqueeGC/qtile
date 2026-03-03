import subprocess

def get_bt_status():
    try:
        # 1. Verificar si el adaptador está encendido
        show_output = subprocess.check_output(["bluetoothctl", "show"], stderr=subprocess.DEVNULL).decode()
        if "Powered: yes" not in show_output:
            return "bluetooth_disabled"

        # 2. Verificar si hay algún dispositivo con 'Connected: yes'
        # Usamos 'devices Connected' para obtener solo los activos
        conn_output = subprocess.check_output(["bluetoothctl", "devices", "Connected"], stderr=subprocess.DEVNULL).decode()
        
        if conn_output.strip():
            return "bluetooth_connected"
        
        # 3. Si está encendido pero no hay nada conectado
        return "bluetooth"

    except Exception:
        # Fallback en caso de error (ej. servicio bluetooth detenido)
        return "bluetooth_disabled"