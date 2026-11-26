import hashlib
import hmac
import os
import sqlite3
from contextlib import contextmanager
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, Iterator, List, Optional

RUTA_BD_POR_DEFECTO = Path(__file__).resolve().parent.parent / "database" / "bioapp.db"
ROLES_VALIDOS = ("imagenes", "senales")

USUARIOS_POR_DEFECTO = (
    ("user_img", "img123", "Usuario de Imágenes", "imagenes"),
    ("user_sen", "sen123", "Usuario de Señales", "senales"),
)

ESQUEMA_SQL = """
CREATE TABLE IF NOT EXISTS usuarios (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    username        TEXT    NOT NULL UNIQUE,
    password        TEXT    NOT NULL,
    nombre_completo TEXT    NOT NULL,
    rol             TEXT    NOT NULL CHECK (rol IN ('imagenes', 'senales'))
);

CREATE TABLE IF NOT EXISTS historial_sesiones (
    id_sesion     INTEGER PRIMARY KEY AUTOINCREMENT,
    id_usuario    INTEGER NOT NULL,
    nombre        TEXT    NOT NULL,
    rol           TEXT    NOT NULL CHECK (rol IN ('imagenes', 'senales')),
    fecha_ingreso TEXT    NOT NULL,
    hora_ingreso  TEXT    NOT NULL,
    FOREIGN KEY (id_usuario) REFERENCES usuarios (id)
);

CREATE TABLE IF NOT EXISTS registros_dicom (
    id_registro     INTEGER PRIMARY KEY AUTOINCREMENT,
    id_usuario      INTEGER NOT NULL,
    nombre_paciente TEXT,
    modalidad       TEXT,
    filas           INTEGER,
    columnas        INTEGER,
    voxel_x_mm      REAL,
    voxel_y_mm      REAL,
    voxel_z_mm      REAL,
    ruta_carpeta    TEXT,
    fecha_carga     TEXT    NOT NULL,
    FOREIGN KEY (id_usuario) REFERENCES usuarios (id)
);
"""

CAMPOS_REGISTRO_DICOM = (
    "nombre_paciente",
    "modalidad",
    "filas",
    "columnas",
    "voxel_x_mm",
    "voxel_y_mm",
    "voxel_z_mm",
    "ruta_carpeta",
)


def _generar_hash(password: str, sal_hex: Optional[str] = None) -> str:
    sal_hex = sal_hex or os.urandom(16).hex()
    derivado = hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), bytes.fromhex(sal_hex), 100_000
    ).hex()
    return f"{sal_hex}${derivado}"


def _verificar_hash(password: str, almacenado: str) -> bool:
    try:
        sal_hex, _ = almacenado.split("$", 1)
    except ValueError:
        return False
    return hmac.compare_digest(_generar_hash(password, sal_hex), almacenado)


class BaseDatos:
    def __init__(self, ruta_bd: Optional[str] = None) -> None:
        self.ruta_bd = Path(ruta_bd) if ruta_bd else RUTA_BD_POR_DEFECTO
        self.ruta_bd.parent.mkdir(parents=True, exist_ok=True)
        self.inicializar()

    @contextmanager
    def _conexion(self) -> Iterator[sqlite3.Connection]:
        conexion = sqlite3.connect(str(self.ruta_bd))
        conexion.row_factory = sqlite3.Row
        conexion.execute("PRAGMA foreign_keys = ON")
        try:
            yield conexion
            conexion.commit()
        except Exception:
            conexion.rollback()
            raise
        finally:
            conexion.close()

    def inicializar(self) -> None:
        with self._conexion() as con:
            con.executescript(ESQUEMA_SQL)
            for username, password, nombre, rol in USUARIOS_POR_DEFECTO:
                existe = con.execute(
                    "SELECT 1 FROM usuarios WHERE username = ?", (username,)
                ).fetchone()
                if not existe:
                    con.execute(
                        "INSERT INTO usuarios (username, password, nombre_completo, rol) "
                        "VALUES (?, ?, ?, ?)",
                        (username, _generar_hash(password), nombre, rol),
                    )

    def validar_usuario(self, username: str, password: str) -> Optional[Dict[str, Any]]:
        with self._conexion() as con:
            fila = con.execute(
                "SELECT id, username, password, nombre_completo, rol "
                "FROM usuarios WHERE username = ?",
                (username.strip(),),
            ).fetchone()
        if fila is None or not _verificar_hash(password, fila["password"]):
            return None
        return {
            "id_usuario": fila["id"],
            "username": fila["username"],
            "nombre": fila["nombre_completo"],
            "rol": fila["rol"],
        }

    def registrar_sesion(self, id_usuario: int, nombre: str, rol: str) -> Dict[str, Any]:
        ahora = datetime.now()
        fecha = ahora.strftime("%Y-%m-%d")
        hora = ahora.strftime("%H:%M:%S")
        with self._conexion() as con:
            cursor = con.execute(
                "INSERT INTO historial_sesiones "
                "(id_usuario, nombre, rol, fecha_ingreso, hora_ingreso) "
                "VALUES (?, ?, ?, ?, ?)",
                (id_usuario, nombre, rol, fecha, hora),
            )
            id_sesion = cursor.lastrowid
        return {"id_sesion": id_sesion, "fecha_ingreso": fecha, "hora_ingreso": hora}

    def listar_historial(self, id_usuario: Optional[int] = None) -> List[Dict[str, Any]]:
        consulta = "SELECT * FROM historial_sesiones"
        parametros: tuple = ()
        if id_usuario is not None:
            consulta += " WHERE id_usuario = ?"
            parametros = (id_usuario,)
        consulta += " ORDER BY id_sesion DESC"
        with self._conexion() as con:
            return [dict(f) for f in con.execute(consulta, parametros).fetchall()]

    def insertar_registro_dicom(self, id_usuario: int, datos: Dict[str, Any]) -> int:
        faltantes = [c for c in CAMPOS_REGISTRO_DICOM if c not in datos]
        if faltantes:
            raise KeyError(f"Faltan campos del registro DICOM: {faltantes}")
        valores = [datos[c] for c in CAMPOS_REGISTRO_DICOM]
        fecha_carga = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with self._conexion() as con:
            cursor = con.execute(
                "INSERT INTO registros_dicom "
                "(id_usuario, nombre_paciente, modalidad, filas, columnas, "
                "voxel_x_mm, voxel_y_mm, voxel_z_mm, ruta_carpeta, fecha_carga) "
                "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (id_usuario, *valores, fecha_carga),
            )
            return cursor.lastrowid

    def listar_registros_dicom(self, id_usuario: Optional[int] = None) -> List[Dict[str, Any]]:
        consulta = "SELECT * FROM registros_dicom"
        parametros: tuple = ()
        if id_usuario is not None:
            consulta += " WHERE id_usuario = ?"
            parametros = (id_usuario,)
        consulta += " ORDER BY id_registro DESC"
        with self._conexion() as con:
            return [dict(f) for f in con.execute(consulta, parametros).fetchall()]
