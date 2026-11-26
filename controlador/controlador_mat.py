from controlador.controlador_base import ControladorBase
from modelo.modelo_mat import ModeloMat
from vista.vista_principal import VentanaSenales


class ControladorMat(ControladorBase):
    """Integrante 4."""

    def __init__(self, vista: VentanaSenales, modelo: ModeloMat) -> None:
        super().__init__()
        self.vista = vista
        self.modelo = modelo

    def conectar_senales(self) -> None:
        pass

    def cargar_mat(self) -> None:
        pass

    def seleccionar_llave(self, llave: str) -> None:
        pass

    def convertir_a_2d(self) -> None:
        pass

    def aplicar_operacion_canales(self) -> None:
        pass

    def calcular_promedio_desviacion(self) -> None:
        pass
