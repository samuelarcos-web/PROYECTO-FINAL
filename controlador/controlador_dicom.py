from controlador.controlador_base import ControladorBase
from modelo.modelo_dicom import ModeloDicom
from vista.vista_principal import VentanaImagenes


class ControladorDicom(ControladorBase):
    """Integrante 2."""

    def __init__(self, vista: VentanaImagenes, modelo: ModeloDicom) -> None:
        super().__init__()
        self.vista = vista
        self.modelo = modelo

    def conectar_senales(self) -> None:
        pass

    def cargar_carpeta_dicom(self) -> None:
        pass

    def mostrar_informacion_dataset(self) -> None:
        pass

    def guardar_registro_en_bd(self) -> None:
        pass

    def cambiar_plano(self) -> None:
        pass

    def cambiar_corte(self, indice: int) -> None:
        pass

    def actualizar_visualizacion(self) -> None:
        pass
