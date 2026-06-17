import cv2
import numpy as np


# Projective Transformation

img = cv2.imread("ucak.png")

y,x = img.shape[:2]



src_points = np.float32([
    [0,0],
    [x-1,0],
    [0,y-1],
    [x-1,y-1]
])

dst_points = np.float32([
    [0,0],
    [x-1,0],
    [int((x-1)*0.33),y-1],
    [int((x-1)*0.5),y-1]
])

projective_matrix = cv2.getPerspectiveTransform(src_points,dst_points)

img_output = cv2.warpPerspective(img,projective_matrix,(x,y))

cv2.imshow("Pencere",img_output)
cv2.waitKey(0)
cv2.destroyAllWindows()