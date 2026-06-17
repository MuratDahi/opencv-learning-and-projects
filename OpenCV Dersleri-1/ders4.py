import cv2
import numpy as np

cizim = False
mod = False
xi, yi = -1, -1

def draw(event, x, y, flags, param):
    global cizim, xi, yi, mod

    if event == cv2.EVENT_LBUTTONDOWN:
        cizim = True
        xi, yi = x, y

    elif event == cv2.EVENT_MOUSEMOVE:
        if cizim:
            if mod:
                cv2.circle(img, (x, y), 10, (100, 50, 0), 1)
            else:
                temp = img.copy()  # daha düzgün çizim için
                cv2.rectangle(temp, (xi, yi), (x, y), (0, 255, 0), -1)
                cv2.imshow("paint", temp)

    elif event == cv2.EVENT_LBUTTONUP:
        cizim = False
        if mod:
            cv2.circle(img, (x, y), 5, (100, 50, 0), -1)
        else:
            cv2.rectangle(img, (xi, yi), (x, y), (0, 255, 0), -1)


img = np.zeros((512, 512, 3), np.uint8)

cv2.namedWindow("paint")
cv2.setMouseCallback("paint", draw)

while True:
    cv2.imshow("paint", img)
    key = cv2.waitKey(1) & 0xFF
    if key == ord("q"):
        break
    elif key == ord("m"):
        mod = not mod

cv2.destroyAllWindows()