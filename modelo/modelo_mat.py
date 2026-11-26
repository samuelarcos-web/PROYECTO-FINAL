from typing import TYPE_CHECKING, Dict, List, Optional, Tuple

if TYPE_CHECKING:
    import numpy as np

OPERACIONES_VALIDAS: Tuple[str, ...] = ("suma", "resta", "multiplicacion")


class ModeloMat:
    """Integrante 4."""

    def __init__(self) -> None:
        self.ruta_archivo: Optional[str] = None
        self.contenido: Optional[dict] = None
        self.llave_actual: Optional[str] = None
        self.matriz_3d: Optional["np.ndarray"] = None

    def cargar_mat(self, ruta_archivo: str) -> None:
        pass

    def listar_llaves(self) -> List[str]:
        pass

    def validar_arreglo(self, llave: str) -> bool:
        pass

    def seleccionar_llave(self, llave: str) -> "np.ndarray":
        """Lanza ValueError('No es un arreglo, vuelva a intentarlo') si la llave no es un arreglo."""
        pass

    def reshape_3d_a_2d(self) -> "np.ndarray":
        pass

    def operar_canales(
        self,
        operacion: str,
        canales: List[int],
        punto_min: int,
        punto_max: int,
    ) -> Tuple["np.ndarray", "np.ndarray"]:
        """Devuelve (canales_recortados, resultado) en el rango [punto_min, punto_max]."""
        pass

    def promedio_desviacion(self, ejes: Tuple[int, int]) -> Dict[str, "np.ndarray"]:
        """Claves: promedio, desviacion, forma."""
        pass
