import cv2      #type: ignore
import numpy as np
import time

def function(event, x, y, flags, param):
    global xStr, yStr
    global xEnd, yEnd
    global drawing
    global capture
    if event == cv2.EVENT_LBUTTONDOWN:
        if capture:
            xStr, yStr = x, y
            drawing = True
            dark_wallpaper
            cv2.rectangle(img, (0, 0), (500, 500), (61, 157, 255), 2)
    if event == cv2.EVENT_MOUSEMOVE:
        if capture: 
            if drawing:
                dark_wallpaper()
                cv2.rectangle(img, (0, 0), (500, 500), (61, 157, 255), 2)
                cv2.rectangle(img, (xStr, yStr), (x, y), (255, 255, 255), 2)
    if event == cv2.EVENT_LBUTTONUP:
        if capture:
            drawing = False
            capture = False
            xEnd, yEnd = x, y
            
            print = img[yStr:yEnd, xStr:xEnd]
            cv2.imwrite("print.png", print)

            light_wallpaper()
            cv2.imshow("Colors", img)
            cv2.waitKey(75) 
            wallpaper() 

img = np.full((500, 500, 3), (255, 255, 255), np.uint8)
cv2.namedWindow("Colors")
cv2.setMouseCallback("Colors", function)

def wallpaper():
    cv2.rectangle(img, (0, 0),   (500, 100), (46, 46, 198), -1)
    cv2.rectangle(img, (0, 100), (500, 200), (244, 146, 13), -1)
    cv2.rectangle(img, (0, 200), (500, 300), (85, 235, 255), -1)
    cv2.rectangle(img, (0, 300), (500, 400), (95, 13, 100), -1)
    cv2.rectangle(img, (0, 400), (500, 500), (156, 255, 0), -1)

def dark_wallpaper():
    cv2.rectangle(img, (0, 0),   (500, 100), (30, 30, 138), -1)
    cv2.rectangle(img, (0, 100), (500, 200), (164, 103, 9), -1)
    cv2.rectangle(img, (0, 200), (500, 300), (55, 165, 175), -1)
    cv2.rectangle(img, (0, 300), (500, 400), (65, 9, 70), -1)
    cv2.rectangle(img, (0, 400), (500, 500), (104, 170, 0), -1)

def light_wallpaper():
    cv2.rectangle(img, (0, 0),   (500, 100), (180, 180, 255), -1)
    cv2.rectangle(img, (0, 100), (500, 200), (255, 200, 100), -1)
    cv2.rectangle(img, (0, 200), (500, 300), (200, 255, 255), -1)
    cv2.rectangle(img, (0, 300), (500, 400), (180, 60, 140), -1)
    cv2.rectangle(img, (0, 400), (500, 500), (200, 255, 100), -1)


wallpaper()

drawing = False
capture = False

while True:
    cv2.imshow("Colors", img)
    print(capture)

    key = cv2.waitKey(1) & 0xFF

    if key == 27:
        break
    if key == 13:
        capture = True
        dark_wallpaper()
        cv2.rectangle(img, (0, 0), (500, 500), (61, 157, 255), 2)
        
        

cv2.destroyAllWindows()
