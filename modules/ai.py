"""
=============================================================
  modules/ai.py
  Integración con GPT-4o para mejorar contenido del CV
=============================================================
"""

import base64
import json

try:
    from openai import OpenAI
except ImportError:
    raise ImportError("❌  Instala openai:  pip install openai")

MODEL = "gpt-4o"


def _imagen_a_base64(ruta: str) -> str:
    with open(ruta, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")


def _construir_prompt(datos: dict) -> str:
    return f"""
Eres un experto en recursos humanos y redacción de currículums profesionales.
El candidato te proporciona sus datos y una foto de perfil.

DATOS DEL CANDIDATO:
{json.dumps(datos, ensure_ascii=False, indent=2)}

TAREAS:
1. Escribe un "resumen_profesional" atractivo de 3-4 oraciones para la sección
   de perfil del CV. Adáptalo al cargo: "{datos['cargo']}".
2. Para cada entrada de "experiencia", genera una "descripcion_mejorada" de 2-3
   viñetas (usa "•") describiendo logros concretos, partiendo de las funciones
   indicadas.
3. Sugiere 5 habilidades adicionales relevantes para "{datos['cargo']}" que no
   estén ya listadas. Devuélvelas como lista "habilidades_sugeridas".
4. Evalúa la foto de perfil y devuelve un comentario breve en "feedback_foto"
   (profesionalismo, iluminación, encuadre).
5. Un "consejo_general" de 1-2 oraciones para mejorar el CV.

Responde ÚNICAMENTE con un objeto JSON válido con las claves:
resumen_profesional, experiencia_mejorada (lista con campos "empresa" y
"descripcion"), habilidades_sugeridas (lista de strings),
feedback_foto, consejo_general.
Sin texto adicional ni bloques de código Markdown.
"""


def _parsear_respuesta(texto: str) -> dict:
    texto = texto.replace("```json", "").replace("```", "").strip()
    try:
        return json.loads(texto)
    except json.JSONDecodeError:
        print("⚠️  Respuesta de GPT no era JSON válido. Usando valores por defecto.")
        return {
            "resumen_profesional":  "Profesional con sólida experiencia en el área.",
            "experiencia_mejorada": [],
            "habilidades_sugeridas": [],
            "feedback_foto":        "No disponible.",
            "consejo_general":      "Adapta el CV a cada oferta y revisa la ortografía.",
        }


def generar_contenido_gpt(datos: dict, ruta_foto: str, api_key: str) -> dict:
    """
    Envía datos + foto a GPT-4o y retorna un dict con:
    - resumen_profesional
    - experiencia_mejorada
    - habilidades_sugeridas
    - feedback_foto
    - consejo_general
    """
    client   = OpenAI(api_key=api_key)
    foto_b64 = _imagen_a_base64(ruta_foto)

    print("\n🤖  Consultando GPT-4o para mejorar el contenido...")

    response = client.chat.completions.create(
        model=MODEL,
        max_tokens=1500,
        messages=[{
            "role": "user",
            "content": [
                {"type": "text", "text": _construir_prompt(datos)},
                {
                    "type": "image_url",
                    "image_url": {
                        "url":    f"data:image/jpeg;base64,{foto_b64}",
                        "detail": "low",
                    }
                },
            ]
        }]
    )

    texto = response.choices[0].message.content.strip()
    return _parsear_respuesta(texto)
