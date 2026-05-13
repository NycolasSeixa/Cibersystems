import cv2
import numpy as np
import random

def function(event, x, y, flags, param):
        global Xspeed, Yspeed
        global b, g, r
        if event == cv2.EVENT_MOUSEWHEEL:
            if flags > 0: # UScroll
                Xspeed+=1 
                Yspeed+=1
            if flags < 0: # DScroll
                Xspeed-=1 
                Yspeed-=1
        if event == cv2.EVENT_LBUTTONDOWN:
            Xspeed = Xspeed *-1
        if event == cv2.EVENT_RBUTTONDOWN:
            Yspeed = Yspeed *-1
        if event == cv2.EVENT_MBUTTONDOWN:
            Xspeed = Xspeed *-1
            Yspeed = Yspeed *-1
            if Xdirect == 1: Xdirect = 0
            else: Xdirect = 1
            if Ydirect == 1: Ydirect = 0
            else: Ydirect = 1

# |=== RECT ===|
img = np.full((1000, 1860, 3), (255, 255, 255), np.uint8)
cv2.namedWindow("Static")
cv2.setMouseCallback("Static", function)    



# |=== COLOR ===|
b, bSum, bCh = 0, 2, 1
g, gSum, gCh = 0, 2, 1
r, rSum, rCh = 0, 2, 1

colorMax = 255
colorMin = 50

# |=== POS ===|
Xpos, Xdirct = random.randint(100,1760), random.randint(0,1) 
Ypos, Ydirct = random.randint(100,900), random.randint(0,1)
Xspeed = 2 
Yspeed = 2

img.fill(0)  

while True:

    # |=== XPOS ===|
    if Xdirct == 1:
        Xpos += Xspeed  
        if Xpos >= 1860:
            Xpos = 1860
            Xdirct = 0
            Xspeed = random.randint(1,3)
    else:
        Xpos -= Xspeed 
        if Xpos <= 0: 
            Xpos = 0
            Xdirct = 1
            Xspeed = random.randint(-3,-1)
    
    if Xpos < -1:  Xspeed = (Xspeed * -1)
    if Xpos > 1861: xspeed = (Xspeed * -1)

    # |=== YPOS ===|'
    if Ydirct == 1:
        Ypos += Yspeed  
        if Ypos >= 1000:
            Ypos = 1000
            Ydirct = 0
            Yspeed = random.randint(1,3)
    else:
        Ypos -= Yspeed 
        if Ypos <= 0: 
            Ypos = 0
            Ydirct = 1
            Yspeed = random.randint(-3,-1)
    
    if Ypos < -1:  Yspeed = (Yspeed * -1)
    if Ypos > 1001: Yspeed = (Yspeed * -1)

    # |=== BGR ===|
    bNew = random.randint(0,80)
    if bNew == 5: 
        bSum = bSum *-1
    if b >= colorMax: bSum = bCh *-1
    if b <= colorMin: bSum = bCh

    gNew = random.randint(0,120)
    if gNew == 5:
        gSum = gSum *-1
    if g >= colorMax: gSum = gCh *-1
    if g <= colorMin: gSum = gCh
    
    rNew = random.randint(0,100)
    if rNew == 5:
        rSum = rSum *-1
    if r >= colorMax: rSum = rCh *-1
    if r <= colorMin: rSum = rCh
    
    b += bSum
    g += gSum
    r += rSum

    bB = b - 50
    gG = g - 50
    rR = r - 50

    # |=== CIRCLE ===|
    print(f'B:{b}, G:{g}, R:{r}')
    # print(Xpos, Ypos)
    cv2.circle      (img, (Xpos,Ypos), 10, (b, g, r), -1)
    cv2.circle      (img, (Xpos,Ypos), 6, (bB, gG, rR), -1)
    
    cv2.imshow("Static", img)

    if cv2.waitKey(10) & 0xFF == 27:  # ESC
        break

cap.release()
cv2.destroyAllWindows()
