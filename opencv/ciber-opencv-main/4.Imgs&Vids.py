import cv2      #type: ignore
import numpy as np

cap = cv2.VideoCapture("Media/gatinho.mp4")
drawing_frame = None

def function(event, x, y, flags, param):
    if event == cv2.EVENT_MOUSEWHEEL:
        cv2.circle(param, (x, y), 15, (0, 0, 255), -1)  # Desenha círculo no frame atualizado

cv2.namedWindow("Catto")

while cap.isOpened():
    ret, frame = cap.read()
    if not ret or cv2.waitKey(20) == 27:  
        break

    drawing_frame = frame.copy()  # Mantém o frame atual para desenhar

    cv2.setMouseCallback("Catto", function, drawing_frame)  # Passa o frame para o callback
    cv2.imshow("Catto", drawing_frame)

cap.release()
cv2.destroyAllWindows()
