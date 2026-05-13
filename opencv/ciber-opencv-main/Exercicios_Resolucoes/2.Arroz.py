import cv2      #type: ignore
import numpy as np
import random

img = cv2.imread('./Exercicios_Avaliativos/arroz.jpg')
rice = 0
font = cv2.FONT_HERSHEY_SIMPLEX
line = cv2.LINE_AA

cMin = (180,180,180) 
cMax = (255, 255, 255) 
mascara = cv2.inRange(img, cMin, cMax)

kernel = np.ones((2,2),np.uint8)
aberto = cv2.morphologyEx(mascara, cv2.MORPH_OPEN, kernel, iterations = 2)
c, h = cv2.findContours(aberto, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

for i in c:
    x, y, w, h = cv2.boundingRect(i)
    cv2.rectangle(img, (x - 5, y - 5), (x + w + 5, y + h + 5), (0, 30, 255), 2)
    rice += 1
# cv2.drawContours(img, c, -1, (0, 30, 255), 2)

cv2.rectangle(img, (40, 50), (315, 120), (255, 255, 255), -1)
cv2.putText(img, f'Rice: {rice}', (50,110), font, 2, (0, 30, 255), 1, line)

print(rice)
cv2.imshow("Arroz", img)

cv2.waitKey(0)
cv2.destroyAllWindows()