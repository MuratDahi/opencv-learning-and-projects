import cv2
from matplotlib import pyplot as plt

img = cv2.imread("Ornek/basketbol.png", 0)
cv2.imshow("resim penceresi",img)
print(img)
k = cv2.waitKey(0)

cv2.namedWindow("resim",cv2.WINDOW_NORMAL )
cv2.imshow("resim",img)
plt.imshow(img,cmap="gray")
plt.show()

if(k==27) :
    print("ESC tuşuna basıldı.")
    cv2.imwrite("basketbolGri.png",img)
else :
    print("ESC tuşuna basılmadı.")





cv2.destroyAllWindows()
