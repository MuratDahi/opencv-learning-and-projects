

import cv2
import numpy as np

img = cv2.imread("basketbol.png")

print(img.shape)

array = np.zeros((625,625,3),dtype=np.uint8)

pixel = img[400,165]

array[:] = pixel


cv2.imshow("pixel",array)

cv2.waitKey(0)