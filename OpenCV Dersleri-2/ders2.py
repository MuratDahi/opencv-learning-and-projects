import cv2
import numpy as np

img1 = cv2.imread("opencv.png")
img2 = cv2.imread("ucak.png")

x,y,z = img1.shape
roi = img2[0:x,0:y]





img1_gray = cv2.cvtColor(img1,cv2.COLOR_BGR2GRAY)
ret,mask = cv2.threshold(img1_gray,15,255,cv2.THRESH_BINARY)

mask_inv = cv2.bitwise_not(mask)

img1_bg = cv2.bitwise_and(roi,roi,mask=mask_inv)

img1_fg = cv2.bitwise_and(img1,img1,mask=mask)

roi = cv2.add(img1_bg,img1_fg)

img2[0:x,0:y] = roi



cv2.imshow("Resim",img1_bg)
cv2.imshow("Bitwise",img2)
cv2.waitKey(0)
cv2.destroyAllWindows()


#img2 = cv2.resize(img2,(img1.shape[1],img1.shape[0]))
#print(img1.shape)
# print(img2.shape)
#
#
# toplam = cv2.addWeighted(img1,0.3,img2,0.7,100)












# x = np.array([[250]], dtype=np.uint8)
# y = np.array([[10]], dtype=np.uint8)
#
# sonuc1 = x+y
# print(sonuc1)
#
# sonuc2 = cv2.add(x,y)
# print(sonuc2)