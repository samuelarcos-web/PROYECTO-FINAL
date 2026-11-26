from pathlib import Path
from typing import Any, Dict, Iterable, Optional, Tuple

from PyQt5 import uic
from PyQt5.QtWidgets import QMainWindow

RUTA_UI = Path(__file__).resolve().parent.parent / "ui"


class _VentanaUi(QMainWindow):
    ARCHIVO_UI: str = ""
    WIDGETS_REQUERIDOS: Tuple[str, ...] = ()

    def __init__(self) -> None:
        super().__init__()
        ruta = RUTA_UI / self.ARCHIVO_UI
        if not ruta.is_file():
            raise FileNotFoundError(
                f"No existe '{ruta}'. Diseñe el archivo en Qt Designer (plantilla 'Main Window') "
                f"y guárdelo como ui/{self.ARCHIVO_UI}."
            )
        uic.loadUi(str(ruta), self)
        self._verificar_widgets(self.WIDGETS_REQUERIDOS)

    def _verificar_widgets(self, nombres: Iterable[str]) -> None:
        faltantes = [n for n in nombres if not hasattr(self, n)]
        if faltantes:
            raise AttributeError(
                f"{self.ARCHIVO_UI}: faltan widgets con estos objectName: {faltantes}"
            )


class VentanaBienvenida(_VentanaUi):
    ARCHIVO_UI = "bienvenida.ui"
    WIDGETS_REQUERIDOS = ("lbl_titulo", "lbl_mensaje_bienvenida", "btn_iniciar")


class VentanaLogin(_VentanaUi):
    ARCHIVO_UI = "login.ui"
    WIDGETS_REQUERIDOS = (
        "lbl_titulo_login",
        "lbl_usuario",
        "lbl_password",
        "txt_usuario",
        "txt_password",
        "btn_ingresar",
        "lbl_error",
    )

    def obtener_credenciales(self) -> Tuple[str, str]:
        return self.txt_usuario.text().strip(), self.txt_password.text()

    def mostrar_error(self, mensaje: str) -> None:
        self.lbl_error.setText(mensaje)

    def limpiar(self) -> None:
        self.txt_usuario.clear()
        self.txt_password.clear()
        self.lbl_error.clear()
        self.txt_usuario.setFocus()


class _VentanaSesion(_VentanaUi):
    WIDGETS_SESION = (
        "lbl_id",
        "lbl_nombre",
        "lbl_rol",
        "lbl_fecha",
        "lbl_hora",
        "btn_cerrar_sesion",
    )

    def mostrar_sesion(self, sesion: Dict[str, Any]) -> None:
        self.lbl_id.setText(str(sesion["id_usuario"]))
        self.lbl_nombre.setText(sesion["nombre"])
        self.lbl_rol.setText(sesion["rol"])
        self.lbl_fecha.setText(sesion["fecha_ingreso"])
        self.lbl_hora.setText(sesion["hora_ingreso"])


class VentanaImagenes(_VentanaSesion):
    ARCHIVO_UI = "imagenes.ui"
    WIDGETS_REQUERIDOS = _VentanaSesion.WIDGETS_SESION


class VentanaSenales(_VentanaSesion):
    ARCHIVO_UI = "senales.ui"
    WIDGETS_REQUERIDOS = _VentanaSesion.WIDGETS_SESION


class VistaPrincipal:
    def __init__(self) -> None:
        self.bienvenida = VentanaBienvenida()
        self.login = VentanaLogin()
        self._imagenes: Optional[VentanaImagenes] = None
        self._senales: Optional[VentanaSenales] = None

    def obtener_ventana_imagenes(self) -> VentanaImagenes:
        if self._imagenes is None:
            self._imagenes = VentanaImagenes()
        return self._imagenes

    def obtener_ventana_senales(self) -> VentanaSenales:
        if self._senales is None:
            self._senales = VentanaSenales()
        return self._senales

    def mostrar_bienvenida(self) -> None:
        self.login.hide()
        self.bienvenida.show()

    def mostrar_login(self) -> None:
        self.bienvenida.hide()
        if self._imagenes is not None:
            self._imagenes.hide()
        if self._senales is not None:
            self._senales.hide()
        self.login.limpiar()
        self.login.show()

    def mostrar_ventana_rol(self, ventana: QMainWindow) -> None:
        self.login.hide()
        ventana.show()
