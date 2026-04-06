"""
=============================================================
  modules/pdf_styles.py
  Paleta de colores y estilos para el PDF del CV
=============================================================
"""

from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY

# ── Paleta ────────────────────────────────────────────────────────
COLOR_PRIMARIO   = colors.HexColor("#1A3557")
COLOR_SECUNDARIO = colors.HexColor("#2E86AB")
COLOR_ACENTO     = colors.HexColor("#E8F4F8")
COLOR_TEXTO      = colors.HexColor("#2C2C2C")
COLOR_GRIS       = colors.HexColor("#6B7280")


def get_styles() -> dict:
    """Devuelve un diccionario con todos los ParagraphStyle del CV."""
    return {
        "nombre": ParagraphStyle(
            "nombre", fontName="Helvetica-Bold",
            fontSize=22, textColor=COLOR_PRIMARIO,
            alignment=TA_LEFT, spaceAfter=2,
        ),
        "cargo": ParagraphStyle(
            "cargo", fontName="Helvetica",
            fontSize=13, textColor=COLOR_SECUNDARIO,
            alignment=TA_LEFT, spaceAfter=6,
        ),
        "contacto": ParagraphStyle(
            "contacto", fontName="Helvetica",
            fontSize=9, textColor=COLOR_GRIS,
            alignment=TA_LEFT, spaceAfter=2,
        ),
        "seccion": ParagraphStyle(
            "seccion", fontName="Helvetica-Bold",
            fontSize=11, textColor=COLOR_PRIMARIO,
            spaceBefore=12, spaceAfter=4,
        ),
        "normal": ParagraphStyle(
            "normal", fontName="Helvetica",
            fontSize=9.5, textColor=COLOR_TEXTO,
            alignment=TA_JUSTIFY, spaceAfter=3, leading=14,
        ),
        "bullet": ParagraphStyle(
            "bullet", fontName="Helvetica",
            fontSize=9, textColor=COLOR_TEXTO,
            leftIndent=12, spaceAfter=2, leading=13,
        ),
        "empresa": ParagraphStyle(
            "empresa", fontName="Helvetica-Bold",
            fontSize=10, textColor=COLOR_TEXTO, spaceAfter=1,
        ),
        "periodo": ParagraphStyle(
            "periodo", fontName="Helvetica-Oblique",
            fontSize=8.5, textColor=COLOR_GRIS, spaceAfter=2,
        ),
        "skill": ParagraphStyle(
            "skill", fontName="Helvetica",
            fontSize=9, textColor=COLOR_TEXTO,
            spaceAfter=2, leading=13,
        ),
        "footer": ParagraphStyle(
            "footer", fontName="Helvetica",
            fontSize=7.5, textColor=COLOR_GRIS,
            alignment=TA_CENTER,
        ),
    }
