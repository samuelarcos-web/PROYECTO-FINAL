from typing import TYPE_CHECKING, Any, Dict, List, Optional, Tuple

from modelo.database import BaseDatos

if TYPE_CHECKING:
    import numpy as np

PLANOS_VALIDOS = ("axial", "coronal", "sagital")


class ModeloDicom:
    """Integrante 2."""

    def __init__(self, base_datos: BaseDatos) -> None:
        self.base_datos = base_datos
        self.ruta_carpeta: Optional[str] = None
        self.nombre_paciente: Optional[str] = None
        self.modalidad: Optional[str] = None
        self.filas: Optional[int] = None
        self.columnas: Optional[int] = None
        self.voxel_x_mm: Optional[float] = None
        self.voxel_y_mm: Optional[float] = None
        self.voxel_z_mm: Optional[float] = None
        self.volumen: Optional["np.ndarray"] = None
        self.volumen_2x: Optional["np.ndarray"] = None

    def cargar_carpeta(self, ruta_carpeta: str) -> None:
        pass

    def extraer_metadatos(self) -> Dict[str, Any]:
        """Claves: nombre_paciente, modalidad, filas, columnas, voxel_x_mm, voxel_y_mm, voxel_z_mm, ruta_carpeta."""
        pass

    def guardar_registro(self, id_usuario: int) -> int:
        pass

    def escalar_2x(self) -> "np.ndarray":
        pass

    def reconstruir_volumen_3d(self) -> "np.ndarray":
        pass

    def numero_cortes(self, plano: str) -> int:
        pass

    def obtener_corte(self, plano: str, indice: int) -> "np.ndarray":
        pass

    def obtener_aspect(self, plano: str) -> float:
        pass

    def tabla_informacion(self) -> List[Tuple[str, str]]:
        """Filas (propiedad, valor) para el QTableWidget, incluido el tamaño escalado."""
        pass
