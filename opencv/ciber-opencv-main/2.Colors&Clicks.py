import cv2      #type: ignore
import numpy as np
import random

def att1():
    def function(event, x, y, flags, param):
        global b, g, r
        global rectX, rectY
        global circleX, circleY
        if event == cv2.EVENT_LBUTTONDBLCLK:
            rectX = random.randint(0,500)
            rectY = random.randint(0,500)
            b =    random.randint(0, 255)
            g =    random.randint(0, 255)
            r =    random.randint(0, 255)
            cv2.rectangle(img, (rectX, rectY), (rectX+30,rectY+30), (b,g,r), -1)
        if event == cv2.EVENT_MOUSEWHEEL:
            circleX = random.randint(0,500)
            circleY = random.randint(0,500)
            b =    random.randint(0, 255)
            g =    random.randint(0, 255)
            r =    random.randint(0, 255)
            cv2.circle(img, (circleX, circleY), 30, (b,g,r), -1)

    b = 255
    g = 255
    r = 255

    img = np.full((500, 500, 3), (255, 255, 255), np.uint8)
    cv2.namedWindow("Colors")
    cv2.setMouseCallback("Colors", function)
    
    while True:
        cv2.imshow("Colors", img)
        if cv2.waitKey(10) & 0xFF == 27:
            break
    cv2.destroyAllWindows()

def att2():
    def function(event, x, y, flags, param):
        global b, g, r
        global circleX, circleY
        if event == cv2.EVENT_LBUTTONDBLCLK:
            cv2.circle(img, (x,y), 25, (255,170,50), -1)
        if event == cv2.EVENT_MOUSEWHEEL:
            cv2.circle(img, (x,y), 25, (170,255,50), -1)

    img = np.full((500, 500, 3), (255, 255, 255), np.uint8)
    cv2.namedWindow("Colors")
    cv2.setMouseCallback("Colors", function)
    
    while True:
        cv2.imshow("Colors", img)
        if cv2.waitKey(10) & 0xFF == 27:
            break
    cv2.destroyAllWindows()

def att3():
    def function(event, x, y, flags, param):
        if event == cv2.EVENT_MOUSEWHEEL:
            cv2.circle(img, (x, y), 15, (b, g, r), -1)  # CIRCLO

    img = np.full((500, 500, 3), (255, 255, 255), np.uint8)
    cv2.namedWindow("Colors")
    cv2.setMouseCallback("Colors", function)

    font = cv2.FONT_HERSHEY_SIMPLEX
    line = cv2.LINE_AA
    
    b = 0
    g = 0
    r = 0
    textX = 10
    textY = 15
    posI = 7
    posF = 46
    # tamanho = 39
    numR = 0
    numG = 0
    numB = 0

    cv2.putText(img, f'R: {r}', (textX,textY), font, 0.5, (r, 0, 0), 1, line)
    cv2.putText(img, f'G: {g}', (textX,textY+15), font, 0.5, (0, g, 0), 1, line)
    cv2.putText(img, f'B: {b}', (textX,textY+30), font, 0.5, (0, 0, b), 1, line)


    def rect(r,g, b):
        cv2.rectangle(img, (textX - 20, textY - 20), (textX + 60, textY + 60), (255, 255, 255), -1)
        # BORDA
        cv2.rectangle(img, (textX + 68, textY - 10),(textX + 82, textY + 33), (0, 0, 0), -1)
        # COR
        cv2.rectangle(img, (textX + 70, posF),(textX + 80, posF-numR-numG-numB), (b, g, r), -1)

        cv2.putText(img, f'R: {r}', (textX,textY), font, 0.5, (0, 0, r), 1, line)
        cv2.putText(img, f'G: {g}', (textX,textY+15), font, 0.5, (0, g, 0), 1, line)
        cv2.putText(img, f'B: {b}', (textX,textY+30), font, 0.5, (b, 0, 0), 1, line)

    while True:
        cv2.imshow("Colors", img)
        rect(r, g, b)

        key = cv2.waitKey(10) & 0xFF
        
        if key == 27: break     # ESC
        
        elif key == 114:        # R
            r = min(r + 10, 255)


            numR = min(numR + 1, 13)
            rect(r,g,b)

        elif key == 103:        # G
            g = min(g + 10, 255)
            numG = min(numG + 1, 13)
            rect(r,g,b)
        
        elif key == 98:         # B
            b = min(b + 10, 255)
            numB = min(numB + 1, 13)
            rect(r,g,b)

        elif key == 102:        # F
            r=0
            g=0
            b=0
            numR=0
            numG=0
            numB=0
            rect(r,g,b)

    cv2.destroyAllWindows()

att3()
 