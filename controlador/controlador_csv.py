from controlador.controlador_base import ControladorBase
from modelo.modelo_csv import ModeloCsv
from vista.vista_principal import VentanaSenales


class ControladorCsv(ControladorBase):
    """Integrante 3."""

    def __init__(self, vista: VentanaSenales, modelo: ModeloCsv) -> None:
        super().__init__()
        self.vista = vista
        self.modelo = modelo

    def conectar_senales(self) -> None:
        pass

    def cargar_csv(self) -> None:
        pass

    def mostrar_info_describe(self) -> None:
        pass

    def llenar_combos_columnas(self) -> None:
        pass

    def graficar_stem(self) -> None:
        pass

    def graficar_histograma(self) -> None:
        pass

    def graficar_scatter(self) -> None:
        pass

    def graficar_diferencia_interhemisferica(self) -> None:
        pass
