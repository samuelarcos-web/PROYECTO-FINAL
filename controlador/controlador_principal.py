from typing import Any, Dict, List, Optional

from controlador.controlador_base import ControladorBase
from controlador.controlador_csv import ControladorCsv
from controlador.controlador_dicom import ControladorDicom
from controlador.controlador_mat import ControladorMat
from controlador.controlador_procesamiento_imagen import ControladorProcesamientoImagen
from modelo.database import BaseDatos
from modelo.modelo_csv import ModeloCsv
from modelo.modelo_dicom import ModeloDicom
from modelo.modelo_mat import ModeloMat
from modelo.procesamiento_imagen import ProcesamientoImagen
from vista.vista_principal import VistaPrincipal


class ControladorPrincipal:
    def __init__(self, modelo: BaseDatos, vista: VistaPrincipal) -> None:
        self.modelo = modelo
        self.vista = vista
        self.sesion: Optional[Dict[str, Any]] = None
        self._subcontroladores: Dict[str, List[ControladorBase]] = {}
        self._conectar_senales_principales()

    def iniciar(self) -> None:
        self.vista.mostrar_bienvenida()

    def _conectar_senales_principales(self) -> None:
        self.vista.bienvenida.btn_iniciar.clicked.connect(self._ir_a_login)
        self.vista.login.btn_ingresar.clicked.connect(self._validar_login)
        self.vista.login.txt_password.returnPressed.connect(self._validar_login)

    def _ir_a_login(self) -> None:
        self.vista.mostrar_login()

    def _validar_login(self) -> None:
        username, password = self.vista.login.obtener_credenciales()
        if not username or not password:
            self.vista.login.mostrar_error("Ingrese usuario y contraseña.")
            return

        usuario = self.modelo.validar_usuario(username, password)
        if usuario is None:
            self.vista.login.mostrar_error("Usuario o contraseña incorrectos.")
            return

        registro = self.modelo.registrar_sesion(
            usuario["id_usuario"], usuario["nombre"], usuario["rol"]
        )
        self.sesion = {**usuario, **registro}
        self._abrir_ventana_por_rol()

    def _abrir_ventana_por_rol(self) -> None:
        rol = self.sesion["rol"]
        if rol == "imagenes":
            ventana = self.vista.obtener_ventana_imagenes()
        elif rol == "senales":
            ventana = self.vista.obtener_ventana_senales()
        else:
            self.vista.login.mostrar_error("Rol no reconocido.")
            return

        if rol not in self._subcontroladores:
            self._subcontroladores[rol] = self._crear_subcontroladores(rol, ventana)
            ventana.btn_cerrar_sesion.clicked.connect(self._cerrar_sesion)

        for controlador in self._subcontroladores[rol]:
            controlador.establecer_sesion(self.sesion)

        ventana.mostrar_sesion(self.sesion)
        self.vista.mostrar_ventana_rol(ventana)

    def _crear_subcontroladores(self, rol: str, ventana) -> List[ControladorBase]:
        if rol == "imagenes":
            modelo_dicom = ModeloDicom(self.modelo)
            controladores: List[ControladorBase] = [
                ControladorDicom(ventana, modelo_dicom),
                ControladorProcesamientoImagen(ventana, ProcesamientoImagen(), modelo_dicom),
            ]
        else:
            controladores = [
                ControladorCsv(ventana, ModeloCsv()),
                ControladorMat(ventana, ModeloMat()),
            ]
        for controlador in controladores:
            controlador.conectar_senales()
        return controladores

    def _cerrar_sesion(self) -> None:
        self.sesion = None
        self.vista.mostrar_login()
