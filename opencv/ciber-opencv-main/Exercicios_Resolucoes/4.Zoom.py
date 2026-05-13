import cv2
import numpy as np

def function(event, x, y, flags, param):
    global zoom
    if event == cv2.EVENT_MOUSEWHEEL:
        if flags > 0:
            zoom += 0.1
        if flags < 0:
            zoom -= 0.1

img = cv2.imread('./Exercicios_Avaliativos/yodinha.jpg')
if img is None:
    print("Imagem não encontrada")
    exit()

yoda_height, yoda_width = img.shape[:2]

window_height, window_width = yoda_height // 2, yoda_width // 2
window = np.full((window_height, window_width, 3), (255, 255, 255), np.uint8)

zoom = 1.0
cv2.namedWindow("Yoda")
cv2.setMouseCallback("Yoda", function)

while True:
    yoda_resized = cv2.resize(img, (int(yoda_width * zoom), int(yoda_height * zoom)))
    h, w = yoda_resized.shape[:2]

    if h > window_height or w > window_width:
        h_offset = (window_height - min(h, window_height)) // 2
        w_offset = (window_width - min(w, window_width)) // 2
        window.fill(255)
        window[h_offset:h_offset+h, w_offset:w_offset+w] = yoda_resized[:min(h, window_height), :min(w, window_width)]
    else:
        h_offset = (window_height - h) // 2
        w_offset = (window_width - w) // 2
        window.fill(255)
        window[h_offset:h_offset+h, w_offset:w_offset+w] = yoda_resized

    cv2.imshow("Yoda", window)

    if cv2.waitKey(10) & 0xFF == 27:
        break

cv2.destroyAllWindows()
