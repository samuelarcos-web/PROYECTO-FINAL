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

Parte del Integrante 3: procesamiento de imágenes y señales CSV
1. Ingreso
Ejecute python main.py, pulse el botón de inicio e ingrese: user_img / img123 para imágenes o user_sen / sen123 para señales. Arriba siempre se muestran ID, nombre, rol, fecha y hora de ingreso, y el botón Cerrar sesión (vuelve al login).
2. Procesamiento de imágenes (pestaña Procesamiento)
Antes, en la pestaña DICOM, cargue una carpeta y pulse Reconstruir volumen 3D / escalar 2x.
N.º
Control
Función
1
Plano (lista)
Elige axial, coronal o sagital y carga el corte central.
2
Corte (número) y "de N"
Número de corte; "de N" es el último disponible.
3
Cargar corte (botón)
Carga el corte y lo normaliza al rango 0–255.
4
Rotación (dial) y etiqueta
Gira la imagen de 0° a 359° en tiempo real; la etiqueta muestra el ángulo.
5
Normalizar y ecualizar (botón)
Aplica ecualización del histograma.
6
Dial de umbral
Valor del umbral, de 0 a 255.
7
Dial de kernel
Tamaño del suavizado gaussiano previo (siempre impar).
8
Tipo (lista)
Tipo de binarización (ver tabla siguiente).
9
Binarizar (botón)
Binariza con umbral, kernel y tipo. Después, al mover los diales o cambiar el tipo, se recalcula solo.
10
Mensaje de estado
Indica qué corte se cargó o qué falta hacer.
11
Área de gráficas
Izquierda: original normalizada. Derecha: resultado, con su título.
Tipo
Efecto
Binary
Mayor que el umbral → 255; el resto → 0.
Binary_inv
Lo contrario de Binary.
Trunc
Los valores mayores que el umbral se igualan al umbral.
ToZero
Conserva los mayores que el umbral; el resto → 0.
ToZero_inv
Conserva los menores o iguales al umbral; el resto → 0.
Uso: elija plano y corte → Cargar corte → gire el dial → Normalizar y ecualizar o Binarizar.
Mensajes: "Cargue una carpeta DICOM…" = falta reconstruir el volumen. "Primero cargue un corte…" = pulse Cargar corte.
3. Señales CSV (pestaña CSV)
N.º
Control
Función
1
Cargar CSV… y ruta
Abre el explorador, carga el archivo y muestra su ruta.
2
Info
Columnas, tipos de dato y número de filas (info() de pandas).
3
Describe
Conteo, media, desviación, mínimo, cuartiles y máximo (describe()).
4
Canal (lista)
Canal para el stem y el histograma.
5
Condición (lista)
Filtra por la columna condición; (Todas) usa todo.
6
Stem
Grafica la señal en el tiempo, con línea vertical en t = 0 ms.
7
Histograma
Distribución de amplitudes del canal.
8
Scatter X / Y y Scatter por condición
Dispersión de dos columnas, un color por condición, con leyenda.
9
Canal A / Canal B y Diferencia interhemisférica
Grafica canal A − canal B en µV a lo largo del tiempo (deben ser distintos).
10
Área de gráficas
Muestra la gráfica dentro de la ventana, con barra para acercar, mover y guardar.
Uso: Cargar CSV… → elija canal y condición → pulse el botón de la gráfica deseada.
Mensajes: "Primero cargue un archivo .csv" = cargue un archivo antes de graficar. "Elija dos canales distintos" = cambie Canal A o B.
