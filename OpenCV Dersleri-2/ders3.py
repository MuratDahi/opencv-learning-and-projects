import cv2
import numpy as np

#
# for i in dir(cv2):
#     if "COLOR" in i:
#         print(i)

cam = cv2.VideoCapture("vardiya_kaydi.avi")

def nothing(x):
    pass

cv2.namedWindow("Orijin",cv2.WINDOW_NORMAL)
cv2.createTrackbar("H1","Orijin",0,359,nothing)
cv2.createTrackbar("H2","Orijin",0,359,nothing)
cv2.createTrackbar("S1","Orijin",0,255,nothing)
cv2.createTrackbar("S2","Orijin",0,255,nothing)
cv2.createTrackbar("V1","Orijin",0,255,nothing)
cv2.createTrackbar("V2","Orijin",0,255,nothing)




while cam.isOpened():
    _,frame = cam.read()

    hsv = cv2.cvtColor(frame,cv2.COLOR_BGR2HSV)
    H1 = cv2.getTrackbarPos("H1","Orijin") /2
    H2 = cv2.getTrackbarPos("H2","Orijin") /2
    S1 = cv2.getTrackbarPos("S1","Orijin") /2
    S2 = cv2.getTrackbarPos("S2","Orijin") /2
    V1 = cv2.getTrackbarPos("V1","Orijin") /2
    V2 = cv2.getTrackbarPos("V2","Orijin") /2


    lower = np.array([H1,V1,S1])
    upper = np.array([H2,V2,S2])
    mask = cv2.inRange(hsv,lower,upper)
    res = cv2.bitwise_and(frame,frame,mask=mask)

    cv2.namedWindow("R1",cv2.WINDOW_NORMAL)
    cv2.namedWindow("R2",cv2.WINDOW_NORMAL)


    cv2.imshow("R1",res)
    cv2.imshow("R2",mask)
    cv2.imshow("Orijin",frame)

    if cv2.waitKey(500) == ord("q"):
        break


