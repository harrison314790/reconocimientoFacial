import cv2
from deepface import DeepFace

RUTA_IMAGEN = "referencia/mi_foto.jpeg"

# Verificar si la imagen de referencia es válida
try:
    embedding_ref = DeepFace.represent(img_path=RUTA_IMAGEN, model_name="Facenet512")
    print("🟢 Embedding cargado correctamente.")
except Exception as e:
    print("❌ Error cargando imagen de referencia:", e)
    exit()

video = cv2.VideoCapture(0)
print("🎥 Reconocimiento iniciado. Presiona Q para salir.")

while True:
    ret, frame = video.read()
    if not ret:
        break

    try:
        result = DeepFace.verify(frame, RUTA_IMAGEN, model_name="Facenet512", enforce_detection=False)

        if result["verified"]:
            text = "Harrison :)"
            color = (0, 255, 0)
        else:
            text = "Desconocido"
            color = (0, 0, 255)

        cv2.putText(frame, text, (30, 40), cv2.FONT_HERSHEY_SIMPLEX,
                    1, color, 2)

    except Exception as e:
        cv2.putText(frame, "No face detected", (30, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

    cv2.imshow("Reconocimiento Facial", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

video.release()
cv2.destroyAllWindows()

