# Sistema de Gestión - Gimnasio TEC Fit (MVC)

Aplicación de escritorio desarrollada en **Python** con **PySide6** aplicando el patrón arquitectónico **Modelo - Vista - Controlador (MVC)**, interfaz diseñada en **Qt Designer** (`.ui`), hoja de estilos externa (`.qss`) y persistencia en archivos de texto (`.txt`).

## Integrantes
* **Integrante 1:** JOSE NAVARRO
* **Integrante 2:** DOMENICA AYLLON

## Estructura del Proyecto

```text
Gimnasio_TECFit_MVC/
├── README.md
├── capturas/
│   ├── prueba1.png
│   ├── prueba2.png
│   ├── prueba3.png
│   ├── prueba4.png
│   ├── prueba5.png
│   └── prueba6.png
└── caso_06/
    ├── clases.txt
    ├── inscripciones.txt
    ├── ventana_gimnasio.ui
    ├── estilo.qss
    ├── modelo.py
    ├── vista.py
    ├── controlador.py
    └── main.py

## Requisitos e Instalación

1. Tener instalado **Python 3.10 o superior**.
2. Instalar la librería **PySide6**:
   ```bash
   pip install PySide6


##Cómo Ejecutar el Programa
Desde la carpeta raíz del proyecto, ejecutar en la terminal:

python caso_06/main.py

##Evidencias de Funcionamiento
1. Listado inicial de clases grupales
2. Validación de campos obligatorios
3. Registro de nueva clase grupal
4. Inscripción a clase y descuento automático de cupos
5. Validación de límite máximo (3 cupos por inscripción)
6. Anulación de inscripción y Reporte General