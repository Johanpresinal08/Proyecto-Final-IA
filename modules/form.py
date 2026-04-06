"""
  modules/form.py
  Recopilación de datos del usuario por consola

"""

from modules.ui import preguntar


def _recopilar_datos_personales() -> dict:
    print("\n" + "═"*55)
    print("INFORMACIÓN PERSONAL")
    print("═"*55)
    return {
        "nombre":    preguntar("Nombre completo"),
        "cargo":     preguntar("Cargo / Profesión que buscas"),
        "email":     preguntar("Correo electrónico"),
        "telefono":  preguntar("Teléfono"),
        "ubicacion": preguntar("Ciudad, País"),
        "linkedin":  preguntar("LinkedIn (opcional)", obligatorio=False),
    }


def _recopilar_educacion() -> list:
    print("\n" + "═"*55)
    print("EDUCACIÓN  (deja en blanco para terminar)")
    print("═"*55)
    educacion = []
    while True:
        titulo = preguntar("Título obtenido (vacío=terminar)", obligatorio=False)
        if not titulo:
            break
        educacion.append({
            "titulo":      titulo,
            "institucion": preguntar("  Institución"),
            "anio":        preguntar("  Año de graduación"),
        })
    return educacion


def _recopilar_experiencia() -> list:
    print("\n" + "═"*55)
    print("EXPERIENCIA LABORAL  (deja en blanco para terminar)")
    print("═"*55)
    experiencia = []
    while True:
        empresa = preguntar("Empresa (vacío=terminar)", obligatorio=False)
        if not empresa:
            break
        experiencia.append({
            "empresa":   empresa,
            "puesto":    preguntar("  Puesto"),
            "periodo":   preguntar("  Período (ej: 2020–2023)"),
            "funciones": preguntar("  Funciones principales (breve)"),
        })
    return experiencia


def _recopilar_habilidades() -> dict:
    print("\n" + "═"*55)
    print("HABILIDADES Y CERTIFICACIONES")
    print("═"*55)
    return {
        "habilidades":     preguntar("Habilidades técnicas (separa con comas)"),
        "idiomas":         preguntar("Idiomas (ej: Español nativo, Inglés B2)"),
        "certificaciones": preguntar("Certificaciones (opcional)", obligatorio=False),
    }


def recopilar_datos() -> dict:
    """Recopila toda la información del candidato y la devuelve como un diccionario."""
    datos = {}
    datos.update(_recopilar_datos_personales())
    datos["educacion"]   = _recopilar_educacion()
    datos["experiencia"] = _recopilar_experiencia()
    datos.update(_recopilar_habilidades())
    return datos
