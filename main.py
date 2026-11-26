import sys

from PyQt5.QtWidgets import QApplication

from controlador.controlador_principal import ControladorPrincipal
from modelo.database import BaseDatos
from vista.vista_principal import VistaPrincipal


def main() -> int:
    app = QApplication(sys.argv)
    modelo = BaseDatos()
    vista = VistaPrincipal()
    controlador = ControladorPrincipal(modelo, vista)
    controlador.iniciar()
    return app.exec_()


if __name__ == "__main__":
    sys.exit(main())
