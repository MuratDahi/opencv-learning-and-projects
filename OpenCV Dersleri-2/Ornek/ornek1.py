import cv2
import numpy as np
from numpy.ma.extras import dstack

img = cv2.imread("defter.png")
h,w = img.shape[0:2]
cv2.namedWindow("Pencere",cv2.WINDOW_NORMAL)
cv2.namedWindow("Output",cv2.WINDOW_NORMAL)
click_count = 0
a = []




def draw(event,x,y,flags,param):
    global click_count,a

    if event == cv2.EVENT_LBUTTONDBLCLK :
        a.append((x,y))
        click_count+=1
        print(a)

        if click_count == 4:
            dst_points = np.float32([
                [0,0],
                [w-1,0],
                [0,h-1],
                [w-1,h-1]
            ])
            src_points = np.float32([
                [a[0][0],a[0][1]],
                [a[1][0], a[1][1]],
                [a[2][0], a[2][1]],
                [a[3][0], a[3][1]]
            ])
            M = cv2.getPerspectiveTransform(src_points,dst_points)
            img_output = cv2.warpPerspective(img,M,(w,h))
            cv2.imshow("Output",img_output)
            a = []
            click_count = 0

cv2.setMouseCallback("Pencere",draw)

while True :
    cv2.imshow("Pencere",img)

    if cv2.waitKey(1) == ord("q") :
        break

cv2.destroyAllWindows()
