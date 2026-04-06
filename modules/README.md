# CV Builder con IA

## Estructura del Proyecto

```
cv_builder/
├── main.py                  # Punto de entrada principal
├── config.py                # Configuración global y constantes
├── requirements.txt         # Dependencias
│
├── modules/
│   ├── __init__.py
│   ├── camera.py            # Captura y formalización de foto
│   ├── form.py              # Recopilación de datos por consola
│   ├── ai_suggestions.py    # Integración con GPT-4o
│   └── pdf_generator.py     # Generación del PDF con ReportLab
│
└── assets/
    └── (fotos generadas)
```

## Instalación

```bash
pip install -r requirements.txt
```

## Uso

```bash
python main.py
```

## Variables de Entorno

```bash
export OPENAI_API_KEY="sk-..."
```
