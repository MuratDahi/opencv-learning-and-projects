import cv2

# Resim Döndürme

img = cv2.imread("matris.png")

y,x = img.shape[:2]

rotation_matrix = cv2.getRotationMatrix2D((x/2,y/2),30,1)
rotation_img = cv2.warpAffine(img,rotation_matrix,(x,y))

cv2.imshow("pencere",rotation_img)
cv2.waitKey()
cv2.destroyAllWindows()
