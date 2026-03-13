from qtile_extras import widget
from qtile_extras.widget.mixins import TooltipMixin

class TooltipUPowerWidget(widget.UPowerWidget, TooltipMixin):
    def __init__(self, **config):
        widget.UPowerWidget.__init__(self, **config)
        TooltipMixin.__init__(self, **config)
        self.add_defaults(TooltipMixin.defaults)
        
        # Sin texto por defecto, se llenará al recibir el primer evento
        self.tooltip_text = ""

    def _configure(self, qtile, bar):
        # Mantiene la estabilidad del widget en la barra
        super()._configure(qtile, bar)

    def update(self, data):
        """
        Actualiza el tooltip directamente con el valor numérico.
        """
        super().update(data)
        
        try:
            percentage = data.get('percentage', 0)
            # Solo el número y el símbolo, sin prefijos
            self.tooltip_text = f"{percentage:.0f}%"
            
        except Exception:
            self.tooltip_text = "--%"
