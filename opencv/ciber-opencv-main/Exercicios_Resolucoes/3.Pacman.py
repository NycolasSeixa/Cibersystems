import cv2  # type: ignore
import numpy as np

video = cv2.VideoCapture('./Exercicios_Avaliativos/pacman.mp4')
fps = video.get(cv2.CAP_PROP_FPS)
total_frames = int(video.get(cv2.CAP_PROP_FRAME_COUNT))
width = int(video.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(video.get(cv2.CAP_PROP_FRAME_HEIGHT))

font = cv2.FONT_HERSHEY_SIMPLEX
line = cv2.LINE_AA

cMin = (0, 200, 200)
cMax = (50, 255, 255)
fixed_width = 30
fixed_height = 30
fourcc = cv2.VideoWriter_fourcc(*"XVID")
output = cv2.VideoWriter("pacman.avi", fourcc, fps, (width, height))

while video.isOpened():
    ret, frame = video.read()
    if not ret:
        break

    fake = frame.copy()
    cv2.rectangle(fake, (0, 340), (490, 360), (0, 30, 255), -1)
    mask = cv2.inRange(fake, cMin, cMax)
    mask_blur = cv2.blur(mask, (5, 5))
    contours, _ = cv2.findContours(mask_blur, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

    if contours:
        c = max(contours, key=cv2.contourArea)
        x, y, w, h = cv2.boundingRect(c)
        center_x = x + w // 2
        center_y = y + h // 2
        start_x = center_x - fixed_width // 2
        start_y = center_y - fixed_height // 2  
        cv2.rectangle(frame, (start_x, start_y), (start_x + fixed_width, start_y + fixed_height), (50, 255, 255), 2)
        cv2.putText(frame, 'Pacman', (center_x - 18, center_y - 20), font, 0.3, (50, 255, 255), 1, line)

    output.write(frame)
    key = cv2.waitKey(15) & 0xFF
    if key == 27: 
        break 

    cv2.imshow('Pacman', frame)
    cv2.imshow('Pacman_Mask', mask)

video.release()
output.release()
cv2.destroyAllWindows()
