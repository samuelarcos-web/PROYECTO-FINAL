from controlador.controlador_base import ControladorBase
from modelo.modelo_dicom import ModeloDicom
from modelo.procesamiento_imagen import ProcesamientoImagen
from vista.vista_principal import VentanaImagenes


class ControladorProcesamientoImagen(ControladorBase):
    """Integrante 3."""

    def __init__(
        self,
        vista: VentanaImagenes,
        modelo: ProcesamientoImagen,
        modelo_dicom: ModeloDicom,
    ) -> None:
        super().__init__()
        self.vista = vista
        self.modelo = modelo
        self.modelo_dicom = modelo_dicom

    def conectar_senales(self) -> None:
        pass

    def rotar_imagen(self, angulo: int) -> None:
        pass

    def ecualizar_corte(self) -> None:
        pass

    def binarizar_corte(self) -> None:
        pass

    def actualizar_umbral(self, valor: int) -> None:
        pass

    def actualizar_kernel(self, valor: int) -> None:
        pass

    def cambiar_tipo_binarizacion(self, tipo: str) -> None:
        pass
