import cv2      #type: ignore
import numpy as np
import random       

def function(event, x, y, flags, param):
    global turn
    global table
    global posX, posY
    if event == cv2.EVENT_LBUTTONDOWN:
        if x >= 100 and x <= 400: 
            if y >= 150 and y <= 250:  # Primeira Linha
                row, col = 0, (x - 100) // 100
            elif y >= 250 and y <= 350:  # Segunda Linha
                row, col = 1, (x - 100) // 100
            elif y >= 350 and y <= 450:  # Terceira Linha
                row, col = 2, (x - 100) // 100
            else:
                return
            
            if table[row][col] == 0:  
                posX = (col * 100) + 150
                posY = (row * 100) + 200]
                if turn % 2 == 0: table[row][col] = 1   # Bolinha
                else:             table[row][col] = 2   # Xis
                play()
        print(table)

def play():
    global turn
    if turn % 2 == 0:
        cv2.circle(img, (posX, posY), 30, (g, b, r), 3)
    else:
        cv2.line(img, (posX - 20, posY - 20), (posX + 20, posY + 20), (g, b, r), 4)
        cv2.line(img, (posX + 20, posY - 20), (posX - 20, posY + 20), (g, b, r), 4)
    turn += 1

img = np.full((500, 500, 3), (255, 255, 255), np.uint8)
cv2.namedWindow("Colors")
cv2.setMouseCallback("Colors", function)

turn = random.randint(0, 10)

table = [ 
    [0, 0, 0],
    [0, 0, 0],
    [0, 0, 0]
]

while True:
    cv2.imshow("Colors", img)
    # Vertical
    cv2.line(img, (200, 150), (200, 450), (130, 230, 255), 5)
    cv2.line(img, (300, 150), (300, 450), (130, 230, 255), 5)
    # Horizontal
    cv2.line(img, (100, 250), (400, 250), (130, 230, 255), 5)
    cv2.line(img, (100, 350), (400, 350), (130, 230, 255), 5)
    
    # Helper Vert
    cv2.line(img, (100, 150), (100, 450), (130, 0, 255), 5)
    cv2.line(img, (400, 150), (400, 450), (130, 0, 255), 5)
    # Helper Horz
    cv2.line(img, (100, 150), (400, 150), (130, 0, 255), 5)
    cv2.line(img, (100, 450), (400, 450), (130, 0, 255), 5)

    # HUD
    cv2.rectangle(img, (0, 0), (500, 100), (255, 255, 255), -1)
    cv2.rectangle(img, (25, 15), (475, 85), (130, 230, 255), -1)
    
    if turn % 2 == 0:
        g, b, r = 170, 255, 50
        cv2.circle(img, (85, 50), 20, (g, b, r), 3)

    else: 
        g, b, r = 255, 170, 50
        cv2.line(img, (85 - 14, 50 - 14), (85 + 14, 50 + 14), (g, b, r), 2)
        cv2.line(img, (85 + 14, 50 - 14), (85 - 14, 50 + 14), (g, b, r), 2)

    if cv2.waitKey(1) & 0xFF == 27: break

cv2.destroyAllWindows()
