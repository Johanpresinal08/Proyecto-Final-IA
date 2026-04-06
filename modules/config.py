"""
config.py
Configuración global: API, rutas, colores y modelo de IA.
"""

import os
from reportlab.lib import colors

# API 
OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
OPENAI_MODEL:   str = "gpt-4o"
MAX_TOKENS:     int = 1500

# Rutas de archivos
ASSETS_DIR:       str = "assets"
FOTO_RAW:         str = f"{ASSETS_DIR}/foto_raw.jpg"
FOTO_FORMAL:      str = f"{ASSETS_DIR}/foto_formal.jpg"
PDF_OUTPUT_DIR:   str = "."

# Colores del PDF
COLOR_PRIMARIO   = colors.HexColor("#1A3557")
COLOR_SECUNDARIO = colors.HexColor("#2E86AB")
COLOR_ACENTO     = colors.HexColor("#E8F4F8")
COLOR_TEXTO      = colors.HexColor("#2C2C2C")
COLOR_GRIS       = colors.HexColor("#6B7280")

# Dimensiones de foto en el PDF
FOTO_ANCHO_CM: float = 2.8
FOTO_ALTO_CM:  float = 3.5
