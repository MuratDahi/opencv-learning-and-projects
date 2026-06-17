import cv2
import numpy as np


def nothing(x):
    pass

img = np.zeros((512,512,3),np.uint8)
cv2.namedWindow("resim")

# En sondaki kısım bir fonksiyondur value başlangıç count bitiştir, bu fonksiyon trackbar ile ilgili olan işlemi gerçekleştiriyor
cv2.createTrackbar("R","resim",0,255,nothing)
cv2.createTrackbar("G","resim",0,255,nothing)
cv2.createTrackbar("B","resim",0,255,nothing)
cv2.createTrackbar("ON/OFF","resim",0,1,nothing)

while True:

    cv2.imshow("resim", img)
    key = cv2.waitKey(1) & 0xFF
    if key == 27:
        break

    r = cv2.getTrackbarPos("R","resim")
    g = cv2.getTrackbarPos("G","resim")
    b = cv2.getTrackbarPos("B","resim")

    switch = cv2.getTrackbarPos("ON/OFF","resim")

    if switch == 1 :
        img[:] = [b,g,r]
    else :
        img[:] = [0,0,0]

cv2.destroyAllWindows()