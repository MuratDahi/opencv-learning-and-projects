import cv2
import numpy as np

# Yeniden boyutlandırma

img = cv2.imread("matris.png")

res = cv2.resize(img,None,fx=1,fy=0.5,interpolation=cv2.INTER_CUBIC)
# res = cv2.resize(img,(300,300))
cv2.imshow("Pencere",res)
cv2.waitKey(0)
cv2.destroyAllWindows()
