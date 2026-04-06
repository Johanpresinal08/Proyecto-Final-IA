# Nombre: Johan Manuel Presinal Morel 
# Matricula: 23-SISN-2-035

"""
  modules/pdf_generator.py
  Construcción del PDF del currículum con ReportLab
"""

from datetime import datetime

try:
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.units import cm
    from reportlab.lib import colors
    from reportlab.platypus import (
        SimpleDocTemplate, Paragraph, Spacer,
        HRFlowable, Table, TableStyle,
        Image as RLImage,
    )
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib.enums import TA_CENTER
except ImportError:
    raise ImportError("Instala reportlab:  pip install reportlab")

from modules.pdf_styles import (
    get_styles,
    COLOR_PRIMARIO, COLOR_SECUNDARIO, COLOR_ACENTO, COLOR_GRIS,
)

# Helpers 

def _hr(color=COLOR_SECUNDARIO, grosor=1):
    return HRFlowable(
        width="100%", thickness=grosor,
        color=color, spaceAfter=4, spaceBefore=0,
    )


def _seccion(titulo: str, es: dict):
    return [Paragraph(titulo, es["seccion"]), _hr()]


# Secciones del CV

def _encabezado(datos: dict, ruta_foto: str, es: dict) -> Table:
    try:
        foto = RLImage(ruta_foto, width=2.8*cm, height=3.5*cm)
    except Exception:
        foto = Paragraph("(foto)", es["normal"])

    info = [
        [Paragraph(datos["nombre"], es["nombre"])],
        [Paragraph(datos["cargo"],  es["cargo"])],
        [Paragraph(f'{datos["email"]}',    es["contacto"])],
        [Paragraph(f'{datos["telefono"]}', es["contacto"])],
        [Paragraph(f'{datos["ubicacion"]}', es["contacto"])],
    ]
    if datos.get("linkedin"):
        info.append([Paragraph(f'{datos["linkedin"]}', es["contacto"])])

    tabla = Table([[foto, info]], colWidths=[3.2*cm, None])
    tabla.setStyle(TableStyle([
        ("VALIGN",        (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING",   (1, 0), (1,  0),  8),
        ("BACKGROUND",    (0, 0), (-1, -1), COLOR_ACENTO),
        ("TOPPADDING",    (0, 0), (-1, -1), 10),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
    ]))
    return tabla


def _perfil(resumen: str, es: dict) -> list:
    return [
        *_seccion("PERFIL PROFESIONAL", es),
        Paragraph(resumen, es["normal"]),
        Spacer(1, 6),
    ]


def _experiencia(datos: dict, sugerencias: dict, es: dict) -> list:
    if not datos["experiencia"]:
        return []

    elementos = [*_seccion("EXPERIENCIA LABORAL", es)]

    exp_mejorada = {
        e["empresa"]: e["descripcion"]
        for e in sugerencias.get("experiencia_mejorada", [])
    }

    for exp in datos["experiencia"]:
        elementos.append(
            Paragraph(f'{exp["puesto"]}  —  <b>{exp["empresa"]}</b>', es["empresa"])
        )
        elementos.append(Paragraph(exp["periodo"], es["periodo"]))

        desc = exp_mejorada.get(exp["empresa"], exp["funciones"])
        if isinstance(desc, list):
            desc = "\n".join(desc)
        for linea in desc.split("\n"):
            linea = linea.strip()
            if linea:
                elementos.append(Paragraph(linea, es["bullet"]))
        elementos.append(Spacer(1, 4))

    return elementos


def _educacion(datos: dict, es: dict) -> list:
    if not datos["educacion"]:
        return []

    elementos = [*_seccion("EDUCACIÓN", es)]
    for edu in datos["educacion"]:
        elementos.append(
            Paragraph(f'<b>{edu["titulo"]}</b>  –  {edu["institucion"]}', es["empresa"])
        )
        elementos.append(Paragraph(edu["anio"], es["periodo"]))
        elementos.append(Spacer(1, 3))
    return elementos


def _habilidades(datos: dict, sugerencias: dict, es: dict) -> list:
    elementos = [*_seccion("HABILIDADES Y COMPETENCIAS", es)]

    base = [s.strip() for s in datos["habilidades"].split(",") if s.strip()]
    sug_raw = sugerencias.get("habilidades_sugeridas", [])
    sug = []
    for s in sug_raw:
        
        limpio = s.strip().lstrip("-–")
        if limpio:
            sug.append(f"{limpio}")

    todos = base + sug

    filas = []
    for i in range(0, len(todos), 2):
        filas.append([
            Paragraph(f"• {todos[i]}", es["skill"]),
            Paragraph(f"• {todos[i+1]}", es["skill"]) if i+1 < len(todos)
            else Paragraph("", es["skill"]),
        ])

    if filas:
        tabla = Table(filas, colWidths=[None, None])
        tabla.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP")]))
        elementos.append(tabla)

    return elementos + [Spacer(1, 4)]


def _idiomas(datos: dict, es: dict) -> list:
    elementos = [*_seccion("IDIOMAS", es)]
    for idioma in datos["idiomas"].split(","):
        elementos.append(Paragraph(f"• {idioma.strip()}", es["skill"]))
    return elementos


def _certificaciones(datos: dict, es: dict) -> list:
    if not datos.get("certificaciones"):
        return []
    elementos = [Spacer(1, 4), *_seccion("CERTIFICACIONES", es)]
    for cert in datos["certificaciones"].split(","):
        elementos.append(Paragraph(f"• {cert.strip()}", es["skill"]))
    return elementos


def _pie(es: dict) -> list:
    return [
        Spacer(1, 12),
        HRFlowable(width="100%", thickness=0.5, color=COLOR_GRIS),
        Paragraph(
            f"Currículum generado el {datetime.now().strftime('%d/%m/%Y')}  •  "
            "Contenido mejorado con IA",
            es["footer"],
        ),
    ]


# Función pública

def generar_pdf(datos: dict, sugerencias: dict,
                ruta_foto: str, ruta_salida: str = "curriculum.pdf") -> str:
    """Construye y guarda el PDF del currículum. Retorna la ruta del archivo."""
    doc = SimpleDocTemplate(
        ruta_salida, pagesize=A4,
        leftMargin=1.8*cm, rightMargin=1.8*cm,
        topMargin=1.5*cm,  bottomMargin=1.5*cm,
    )
    es = get_styles()

    resumen = sugerencias.get(
        "resumen_profesional",
        f"Profesional orientado a {datos['cargo']}."
    )

    story = (
        [_encabezado(datos, ruta_foto, es), Spacer(1, 10)]
        + _perfil(resumen, es)
        + _experiencia(datos, sugerencias, es)
        + _educacion(datos, es)
        + _habilidades(datos, sugerencias, es)
        + _idiomas(datos, es)
        + _certificaciones(datos, es)
        + _pie(es)
    )

    doc.build(story)
    print("PDF generado: {ruta_salida}")
    return ruta_salida