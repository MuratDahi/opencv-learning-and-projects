import cv2
import numpy as np

# Translation

img = cv2.imread("matris.png")

y,x = img.shape[:2]

translation_matrix = np.float32([
    [1,0,50],
    [0,1,100]]
)

img_translation = cv2.warpAffine(img,translation_matrix,(x+50,y+100))

cv2.imshow("Pencere",img_translation)
cv2.waitKey(0)
cv2.destroyAllWindows()