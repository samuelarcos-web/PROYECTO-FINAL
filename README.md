# BioApp – Proyecto Final Informática II (MVC + PyQt5)

Librería GUI: **PyQt5** (`pip install PyQt5` o `conda install pyqt`). Base de datos: **SQLite3** (`database/bioapp.db`, se crea sola al primer arranque).

Usuarios de prueba: `user_img` / `img123` (rol imagenes) y `user_sen` / `sen123` (rol senales).

## Estructura

```
bioapp/
├── main.py
├── requirements.txt
├── modelo/        (sin PyQt)  database.py, modelo_dicom.py, procesamiento_imagen.py, modelo_csv.py, modelo_mat.py
├── vista/         (sin Modelo) vista_principal.py, canvas_matplotlib.py
├── controlador/   controlador_principal.py, controlador_base.py, controlador_dicom.py,
│                  controlador_procesamiento_imagen.py, controlador_csv.py, controlador_mat.py
├── ui/            bienvenida.ui, login.ui, imagenes.ui, senales.ui  (se crean en Qt Designer)
├── database/
└── assets/
```

## Responsables

| Integrante | Archivos |
|---|---|
| 1 | main.py, modelo/database.py, vista/vista_principal.py, controlador/controlador_principal.py, controlador_base.py |
| 2 | modelo/modelo_dicom.py, controlador/controlador_dicom.py |
| 3 | modelo/procesamiento_imagen.py, modelo/modelo_csv.py, controlador/controlador_procesamiento_imagen.py, controlador/controlador_csv.py |
| 4 | modelo/modelo_mat.py, controlador/controlador_mat.py |

Cada integrante agrega los widgets de su parte a `imagenes.ui` / `senales.ui` y los accede desde su controlador mediante `self.vista.<objectName>`.

## Reglas en Qt Designer

- Todas las ventanas se crean con la plantilla **Main Window** (la vista hereda de `QMainWindow`).
- Guardar en `ui/` con el nombre exacto indicado.
- Si falta un archivo o un `objectName`, la vista lanza un error que dice cuál es.
- Para la contraseña: propiedad `echoMode = Password` en `txt_password`.
- Para incrustar una gráfica: un `QWidget` vacío y `incrustar_canvas(self.vista.<contenedor>)` de `vista/canvas_matplotlib.py`.

## objectName

### bienvenida.ui
| Widget | Clase | objectName |
|---|---|---|
| Nombre del aplicativo | QLabel | `lbl_titulo` |
| Mensaje de bienvenida | QLabel | `lbl_mensaje_bienvenida` |
| Botón de inicio | QPushButton | `btn_iniciar` |

### login.ui
| Widget | Clase | objectName |
|---|---|---|
| Título | QLabel | `lbl_titulo_login` |
| Etiqueta usuario | QLabel | `lbl_usuario` |
| Etiqueta contraseña | QLabel | `lbl_password` |
| Campo usuario | QLineEdit | `txt_usuario` |
| Campo contraseña | QLineEdit | `txt_password` |
| Botón ingresar | QPushButton | `btn_ingresar` |
| Mensaje de error | QLabel | `lbl_error` |

### imagenes.ui y senales.ui (mínimo requerido por el Integrante 1)
| Widget | Clase | objectName |
|---|---|---|
| ID de usuario | QLabel | `lbl_id` |
| Nombre | QLabel | `lbl_nombre` |
| Rol | QLabel | `lbl_rol` |
| Fecha de ingreso | QLabel | `lbl_fecha` |
| Hora de ingreso | QLabel | `lbl_hora` |
| Cerrar sesión | QPushButton | `btn_cerrar_sesion` |
