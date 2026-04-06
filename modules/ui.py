# Nombre: Johan Manuel Presinal Morel 
# Matricula: 23-SISN-2-035

"""
  modules/ui.py
  Mensajes de interfaz de usuario en consola
"""


def mostrar_bienvenida():
    print("\n" + "═"*55)
    print("  🎯  CREADOR DE CURRÍCULUM CON IA")
    print("═"*55)


def mostrar_feedback(sugerencias: dict):
    print("\n" + "─"*55)
    print(f"💬  Resumen profesional:\n  {sugerencias.get('resumen_profesional', '')}")
    print(f"\n📸  Feedback de tu foto:\n  {sugerencias.get('feedback_foto', '')}")
    print(f"\n💡  Consejo general:\n  {sugerencias.get('consejo_general', '')}")

    sug = sugerencias.get("habilidades_sugeridas", [])
    if sug:
        print(f"\n🛠️  Habilidades sugeridas por IA: {', '.join(sug)}")
    print("─"*55)


def preguntar(pregunta: str, obligatorio: bool = True) -> str:
    """Solicita un dato por consola, repite si es obligatorio y está vacío."""
    while True:
        respuesta = input(f"  {pregunta}: ").strip()
        if respuesta or not obligatorio:
            return respuesta
        print("  ⚠️  Este campo es obligatorio.")
