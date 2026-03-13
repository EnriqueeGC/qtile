from libqtile import widget
from qtile_extras.widget.mixins import MenuMixin

# Creamos un widget personalizado que hereda de TextBox y MenuMixin
class PowerMenu(widget.TextBox, MenuMixin):
    def __init__(self, **config):
        # Configuramos el icono y el comportamiento
        widget.TextBox.__init__(self, text="󰐥", **config)
        MenuMixin.__init__(self, **config)
        self.add_callbacks({"Button 1": self.show_menu})

    def show_menu(self):
        # Definimos los items del menú siguiendo la estructura de MenuMixin
        menu_items = [
            ("󰌾 Bloquear", "betterlockscreen -l"),
            ("󰤄 Suspender", "systemctl suspend"),
            ("󰑐 Reiniciar", "systemctl reboot"),
            None, # Esto crea un separador
            ("󰐥 Apagar", "systemctl poweroff"),
        ]
        self.display_menu(menu_items)
