# Nombre: Johan Manuel Presinal Morel 
# Matricula: 23-SISN-2-035

from modules.storage import guardar_historial
from modules.ui import mostrar_bienvenida, mostrar_feedback
from modules.camera import capturar_foto, formalizar_foto
from modules.form import recopilar_datos
from modules.ai import generar_contenido_gpt
from modules.pdf_generator import generar_pdf
import os
import sys


def obtener_api_key() -> str:
    api_key = os.getenv("OPENAI_API_KEY", "")
    if not api_key:
        api_key = input("Ingresa tu OpenAI API Key: ").strip()
    if not api_key:
        print("Se requiere una API Key de OpenAI.")
        sys.exit(1)
    return api_key


def obtener_foto() -> str:
    print("\n" + "═"*55)
    print("CAPTURA DE FOTO")
    print("═"*55)
    usar_camara = input("  ¿Tomar foto con la cámara? (s/n): ").strip().lower()

    if usar_camara == "s":
        ruta_raw    = capturar_foto("foto_cv_raw.jpg")
        ruta_formal = formalizar_foto(ruta_raw, "foto_cv_formal.jpg")
    else:
        ruta_manual = input("  Ruta a tu foto (JPG/PNG): ").strip()
        if not os.path.exists(ruta_manual):
            print("Archivo no encontrado.")
            sys.exit(1)
        ruta_formal = formalizar_foto(ruta_manual, "foto_cv_formal.jpg")

    return ruta_formal


def main():
    mostrar_bienvenida()

    api_key    = obtener_api_key()
    datos      = recopilar_datos()
    ruta_foto  = obtener_foto()
    sugerencias = generar_contenido_gpt(datos, ruta_foto, api_key)

    mostrar_feedback(sugerencias)

    nombre_archivo = datos["nombre"].replace(" ", "_").lower()
    ruta_pdf = f"cv_{nombre_archivo}.pdf"
    generar_pdf(datos, sugerencias, ruta_foto, ruta_pdf)

    guardar_historial(datos, ruta_foto, ruta_pdf)

    print(f"\n¡Listo! Tu currículum está en: {os.path.abspath(ruta_pdf)}\n")


if __name__ == "__main__":
    main()