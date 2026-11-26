from typing import Any, Dict, Optional


class ControladorBase:
    def __init__(self) -> None:
        self.sesion: Optional[Dict[str, Any]] = None

    def establecer_sesion(self, sesion: Dict[str, Any]) -> None:
        self.sesion = sesion

    def conectar_senales(self) -> None:
        raise NotImplementedError
