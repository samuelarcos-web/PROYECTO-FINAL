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
# BioApp – Proyecto Final Informática II (MVC + PyQt5)

Librería GUI: **PyQt5** (`pip install PyQt5` o `conda install pyqt`). Base de datos: **MongoDB** (base `bioapp`, colecciones `usuarios`, `historial_sesiones` y `registros_dicom`; se crean solas al primer arranque). Requiere un servidor MongoDB activo; por defecto `mongodb://localhost:27017` (se puede cambiar con las variables de entorno `MONGO_URI` y `MONGO_DB`).

Usuarios de prueba: `user_img` / `img123` (rol imagenes) y `user_sen` / `sen123` (rol senales).

## Cómo ejecutar

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

Antes de ejecutar, el servicio de MongoDB debe estar iniciado. Pruebas: `python -m unittest discover -s tests -v`.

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
├── tests/
├── tools/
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

### imagenes.ui – pestaña Procesamiento (Integrante 3)
| Widget | Clase | objectName |
|---|---|---|
| Pestaña | QWidget | `tab_procesamiento` |
| Plano | QComboBox | `cmb_plano_proc` |
| Número de corte | QSpinBox | `spn_corte_proc` |
| Total de cortes | QLabel | `lbl_total_cortes_proc` |
| Cargar corte | QPushButton | `btn_cargar_corte` |
| Rotación | QDial | `dial_rotacion` |
| Ángulo | QLabel | `lbl_angulo_proc` |
| Normalizar y ecualizar | QPushButton | `btn_ecualizar` |
| Umbral | QDial | `dial_umbral` |
| Valor del umbral | QLabel | `lbl_umbral_proc` |
| Kernel | QDial | `dial_kernel` |
| Valor del kernel | QLabel | `lbl_kernel_proc` |
| Tipo de binarización | QComboBox | `cmb_tipo_binarizacion` |
| Binarizar | QPushButton | `btn_binarizar` |
| Mensaje de estado | QLabel | `lbl_estado_proc` |
| Gráfica incrustada | QWidget | `plot_proc` |

### senales.ui – pestaña CSV (Integrante 3)
| Widget | Clase | objectName |
|---|---|---|
| Cargar CSV | QPushButton | `btn_cargar_csv` |
| Ruta del archivo | QLabel | `lbl_ruta_csv` |
| Info | QPlainTextEdit | `txt_info_csv` |
| Describe | QTableWidget | `tabla_describe_csv` |
| Canal | QComboBox | `cmb_canal_csv` |
| Condición | QComboBox | `cmb_condicion_csv` |
| Stem | QPushButton | `btn_stem` |
| Histograma | QPushButton | `btn_histograma` |
| Scatter X | QComboBox | `cmb_x_scatter` |
| Scatter Y | QComboBox | `cmb_y_scatter` |
| Scatter por condición | QPushButton | `btn_scatter` |
| Canal A | QComboBox | `cmb_canal_a` |
| Canal B | QComboBox | `cmb_canal_b` |
| Diferencia interhemisférica | QPushButton | `btn_diferencia` |
| Gráfica incrustada | QWidget | `plot_csv` |

## Implementación del Integrante 3 – Procesamiento de imágenes y señales .csv

Archivos: `modelo/procesamiento_imagen.py`, `modelo/modelo_csv.py`, `controlador/controlador_procesamiento_imagen.py`, `controlador/controlador_csv.py`, y los widgets agregados en `ui/imagenes.ui` (pestaña *Procesamiento*) y `ui/senales.ui` (pestaña *CSV*).

### Procesamiento de imágenes (pestaña Procesamiento)
1. Cargue una carpeta DICOM y reconstruya el volumen en la pestaña **DICOM**.
2. En **Procesamiento** elija el plano y el número de corte y pulse **Cargar corte**. El corte se ajusta a su proporción física y se normaliza a `uint8` [0, 255].
3. `QDial` de rotación: gira la imagen (0–359°, sentido antihorario) sin recortarla.
4. **Normalizar y ecualizar**: aplica `cv2.equalizeHist` sobre el corte normalizado.
5. **Binarizar**: dos `QDial` independientes (umbral 0–255 y tamaño de kernel) y un `QComboBox` con el tipo (`Binary`, `Binary_inv`, `Trunc`, `ToZero`, `ToZero_inv`). El kernel suaviza con un filtro gaussiano (tamaño impar) antes de umbralizar. Al mover los diales, la binarización se recalcula en vivo.

Todo se dibuja en la misma ventana (canvas incrustado, sin ventanas emergentes).

### Señales .csv (pestaña CSV)
- Se detectan automáticamente la columna `condición`, la columna de tiempo (en ms) y los canales (el resto de columnas numéricas).
- **Info** y **Describe** se muestran en el panel superior.
- **Stem** (con línea vertical en t = 0 ms), **Histograma**, **Scatter** coloreado por condición y **Diferencia interhemisférica** (canal A − canal B).
- `python tools/generar_csv_ejemplo.py` crea `assets/senal_ejemplo.csv` para probar.


