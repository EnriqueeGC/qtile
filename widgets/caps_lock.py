import subprocess
from libqtile.lazy import lazy

def notify_caps(qtile):
    # Verificamos el estado de Caps Lock directamente con xset
    # Usamos subprocess.check_output para obtener la respuesta rápido
    try:
        output = subprocess.check_output(["xset", "q"]).decode("utf-8")
        is_on = "Caps Lock:   on" in output
        
        # Definimos las rutas y valores
        icon_path = "/home/enrique/.config/qtile/icons/"
        image = f"{icon_path}caps_on.png" if is_on else f"{icon_path}caps_off.png"
        value = "100" if is_on else "1"
        
        # Ejecutamos avizo-client de forma asíncrona (sin bloquear Qtile)
        subprocess.Popen(["avizo-client", "--image-path", image, value])
    except Exception as e:
        pass

