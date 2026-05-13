import cv2
import numpy as np
import time

def function(event, x, y, flags, param):
    pass

width, height = 1920, 1080
img = np.full((height, width, 3), (255, 255, 255), np.uint8)
cv2.namedWindow("Osu")
cv2.setMouseCallback("Osu", function)    

b, g, r = 255, 255, 255
centerSize = 60
outerSize = centerSize + 100
centerExpo = 3
outerExpo = centerExpo

last_time = time.time()  # Para controlar o tempo

while True:
    img.fill(0)

    cv2.circle(img, (960, 540), centerSize, (b, g, r), centerExpo)
    cv2.circle(img, (960, 540), centerSize, (b - 50, g - 50, r - 50), -1)
    cv2.circle(img, (960, 540), int(outerSize), (b, g, r), outerExpo)

    current_time = time.time()
    if current_time - last_time >= 0.011:  # 50 ms  
        if outerSize > centerSize:
            outerSize -= 1
        last_time = current_time

    cv2.imshow("Osu", img)

    if cv2.waitKey(1) & 0xFF == 27:  # ESC
        break

cv2.destroyAllWindows()
