# Automatización y Seguridad en Python

Proyecto en Python para procesar, dividir y renombrar archivos PDF de comprobantes de forma automática, separando código, configuración y datos locales.

## Estructura del proyecto

```text
automatizacion-y-seguridad/
├── src/                        # Código fuente del script o módulos
│   └── divisor_y_renombrador_pdf.py
├── tests/                      # Pruebas y datos ficticios (sin datos reales)
│   └── muestras_pdf/
├── config/                     # Configuración editable (reglas, patrones, carpetas)
│   └── config.example.json
├── workspace_local/            # Carpetas de trabajo local (ignorado en Git)
│   ├── entrada/
│   ├── salida/
│   ├── revision_manual/
│   └── logs/
├── .gitignore
├── requirements.txt
└── README.md