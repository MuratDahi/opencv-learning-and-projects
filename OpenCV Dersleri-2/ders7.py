import cv2
import numpy as np

# Affine Transformation

img = cv2.imread("matris.png")

y,x = img.shape[:2]

src_points = np.float32([
    [0,0],
    [x-1,0],
    [0,y-1]
])

dst_points = np.float32([
    [0,0],
    [int((x-1)*0.6),0],
    [int((x-1)*0.4),y-1]
])

affine_matrix = cv2.getAffineTransform(src_points,dst_points)

img_output = cv2.warpAffine(img,affine_matrix,(x,y))

cv2.imshow("Pencere",img_output)
cv2.waitKey(0)
cv2.destroyAllWindows()

