from typing import TYPE_CHECKING, Tuple

if TYPE_CHECKING:
    import numpy as np

TIPOS_BINARIZACION: Tuple[str, ...] = (
    "Binary",
    "Binary_inv",
    "Trunc",
    "ToZero",
    "ToZero_inv",
)


class ProcesamientoImagen:
    """Integrante 3."""

    def normalizar(self, imagen: "np.ndarray") -> "np.ndarray":
        pass

    def rotar(self, imagen: "np.ndarray", angulo_grados: int) -> "np.ndarray":
        pass

    def ecualizar(self, imagen: "np.ndarray") -> "np.ndarray":
        pass

    def binarizar(
        self, imagen: "np.ndarray", umbral: int, kernel: int, tipo: str
    ) -> "np.ndarray":
        pass
