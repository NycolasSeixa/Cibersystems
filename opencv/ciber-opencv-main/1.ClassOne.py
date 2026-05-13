import cv2      #type: ignore
import numpy as np
import random

img = np.zeros((500, 500, 3), np.uint8)
img.fill(255)

cv2.circle      (img, (250,250), 30, (0, 0, 0), -1)
cv2.circle      (img, (250,250), 15, (255, 255, 255), 5)
cv2.circle      (img, (250,250), 5, (255, 255, 255), -1)


cv2.imshow("Window", img)
cv2.waitKey(0)
cv2.destroyAllWindows()

