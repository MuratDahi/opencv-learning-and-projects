import cv2
import numpy as np

siyah_resim = np.zeros((512,512,3),np.uint8)

cv2.imshow("Pencere",siyah_resim)


# cv2.line(siyah_resim,(0,0),(512,512),(255,0,0),5)
# cv2.line(siyah_resim,(0,255),(511,255),(255,0,0),5)
# cv2.line(siyah_resim,(511,0),(0,511),(255,0,0),5)
# cv2.line(siyah_resim,(255,0),(255,511),(255,0,0),5)

# cv2.rectangle(siyah_resim,(50,50),(300,300),(0,0,255),5)
#
# cv2.rectangle(siyah_resim,(300,300),(511,511),(0,0,255),-1)

# cv2.circle(siyah_resim,(255,255),255,(120,120,120),2)
#
# cv2.circle(siyah_resim,(255,255),255,(120,120,120),-1)

# cv2.ellipse(siyah_resim,(255,255),(15,15),135,0,180,(0,0,255),5)

font = cv2.FONT_HERSHEY_COMPLEX

cv2.putText(siyah_resim,'OpenCV',(0,400),font,3,(0,155,255),5,cv2.LINE_AA)









# pts = np.array([
#     [20,30],
#     [100,120],
#     [255,255],
#     [10,400]
# ],np.int32)
#
# pts2 = pts.reshape(-1,1,2)
#
# cv2.polylines(siyah_resim,[pts2],False,(255,255,255),3)

cv2.imshow("Pencere",siyah_resim)






if cv2.waitKey(0) == ord("q") :
    print("Resim kapandı.")


cv2.destroyAllWindows()