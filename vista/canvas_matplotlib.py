from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg, NavigationToolbar2QT
from matplotlib.figure import Figure
from PyQt5.QtWidgets import QVBoxLayout, QWidget


class CanvasMatplotlib(FigureCanvasQTAgg):
    def __init__(self, ancho: float = 5, alto: float = 4, dpi: int = 100) -> None:
        self.figura = Figure(figsize=(ancho, alto), dpi=dpi)
        super().__init__(self.figura)

    def limpiar(self) -> None:
        self.figura.clear()
        self.draw_idle()


def incrustar_canvas(contenedor: QWidget, con_toolbar: bool = False) -> CanvasMatplotlib:
    """Inserta un canvas de Matplotlib dentro de un QWidget vacío creado en Qt Designer."""
    layout = contenedor.layout()
    if layout is None:
        layout = QVBoxLayout(contenedor)
        layout.setContentsMargins(0, 0, 0, 0)
    canvas = CanvasMatplotlib()
    if con_toolbar:
        layout.addWidget(NavigationToolbar2QT(canvas, contenedor))
    layout.addWidget(canvas)
    return canvas
