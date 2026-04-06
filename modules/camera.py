# Nombre: Johan Manuel Presinal Morel 
# Matricula: 23-SISN-2-035

#Captura de foto con webcam y formalización de imagen

try:
    import cv2
except ImportError:
    raise ImportError("Instala opencv-python:  pip install opencv-python")

try:
    from PIL import Image, ImageEnhance
except ImportError:
    raise ImportError("Instala Pillow:  pip install pillow")


def capturar_foto(ruta_salida: str = "foto_cv_raw.jpg") -> str:
    """
    Abre la webcam con una guía de encuadre.
    Presiona ESPACIO para capturar, Q para salir.
    """
    print("\n📷  Abriendo cámara... Presiona [ESPACIO] para capturar, [Q] para salir.")
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        raise RuntimeError("No se pudo abrir la cámara. Verifica que esté conectada.")

    foto = None

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        h, w = frame.shape[:2]
        cv2.ellipse(frame, (w//2, h//2), (w//6, h//4), 0, 0, 360, (0, 255, 0), 2)
        cv2.putText(
            frame, "ESPACIO = Capturar  |  Q = Salir",
            (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2
        )
        cv2.imshow("Captura para CV  –  Centra tu rostro", frame)

        key = cv2.waitKey(1) & 0xFF
        if key == ord(' '):
            foto = frame.copy()
            break
        elif key == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

    if foto is None:
        raise RuntimeError("No se capturó ninguna foto.")

    cv2.imwrite(ruta_salida, foto)
    print("Foto guardada en: {ruta_salida}")
    return ruta_salida


def formalizar_foto(ruta_entrada: str, ruta_salida: str = "foto_cv_formal.jpg") -> str:
    """
    Mejora la foto para uso profesional:
    - Detección y recorte de rostro
    - Ajuste de contraste, nitidez y brillo
    - Redimensionado a tamaño carné (3×4 cm a 300 dpi)
    """
    img     = Image.open(ruta_entrada).convert("RGB")
    cv_img  = cv2.imread(ruta_entrada)
    gray    = cv2.cvtColor(cv_img, cv2.COLOR_BGR2GRAY)
    detector = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )
    rostros = detector.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)

    if len(rostros) > 0:
        x, y, w, h = rostros[0]
        pad_x = int(w * 0.6)
        pad_y = int(h * 0.8)
        iw, ih = img.size
        img = img.crop((
            max(0, x - pad_x),
            max(0, y - pad_y),
            min(iw, x + w + pad_x),
            min(ih, y + h + pad_y),
        ))
        print("Rostro detectado y recortado automáticamente.")
    else:
        print("No se detectó rostro. Usando imagen completa.")

    img = ImageEnhance.Contrast(img).enhance(1.15)
    img = ImageEnhance.Sharpness(img).enhance(1.5)
    img = ImageEnhance.Brightness(img).enhance(1.05)
    img = img.resize((354, 472), Image.LANCZOS)

    img.save(ruta_salida, quality=95)
    print("Foto formal guardada en: {ruta_salida}")
    return ruta_salida
