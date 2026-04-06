import pandas as pd
import os
from datetime import datetime

HISTORIAL_FILE = "historial.xlsx"


def guardar_historial(datos: dict, ruta_foto: str, ruta_pdf: str):
    """Agrega una fila al historial de CVs generados."""

    nueva_fila = {
        "Fecha":     datetime.now().strftime("%d/%m/%Y %H:%M"),
        "Nombre":    datos.get("nombre", ""),
        "Cargo":     datos.get("cargo", ""),
        "Email":     datos.get("email", ""),
        "Teléfono":  datos.get("telefono", ""),
        "Ubicación": datos.get("ubicacion", ""),
        "Foto":      ruta_foto,
        "PDF":       ruta_pdf,
    }

    if os.path.exists(HISTORIAL_FILE):
        df = pd.read_excel(HISTORIAL_FILE)
        df = pd.concat([df, pd.DataFrame([nueva_fila])], ignore_index=True)
    else:
        df = pd.DataFrame([nueva_fila])

    df.to_excel(HISTORIAL_FILE, index=False)
    print(f"Historial actualizado en: {HISTORIAL_FILE}")