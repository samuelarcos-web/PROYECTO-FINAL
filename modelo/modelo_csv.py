from typing import TYPE_CHECKING, List, Optional, Tuple

if TYPE_CHECKING:
    import numpy as np
    import pandas as pd


class ModeloCsv:
    """Integrante 3."""

    def __init__(self) -> None:
        self.ruta_archivo: Optional[str] = None
        self.datos: Optional["pd.DataFrame"] = None

    def cargar_csv(self, ruta_archivo: str) -> None:
        pass

    def obtener_info(self) -> str:
        pass

    def obtener_describe(self) -> "pd.DataFrame":
        pass

    def listar_columnas(self) -> List[str]:
        pass

    def listar_condiciones(self) -> List[str]:
        pass

    def datos_stem(
        self, canal: str, condicion: Optional[str]
    ) -> Tuple["np.ndarray", "np.ndarray"]:
        """Devuelve (tiempo_ms, amplitud_uV)."""
        pass

    def datos_histograma(self, canal: str, condicion: Optional[str]) -> "np.ndarray":
        pass

    def datos_scatter(
        self, columna_x: str, columna_y: str, condicion: Optional[str]
    ) -> Tuple["np.ndarray", "np.ndarray"]:
        pass

    def diferencia_interhemisferica(
        self, canal_a: str, canal_b: str, condicion: Optional[str]
    ) -> Tuple["np.ndarray", "np.ndarray"]:
        """Devuelve (tiempo_ms, diferencia_uV)."""
        pass
