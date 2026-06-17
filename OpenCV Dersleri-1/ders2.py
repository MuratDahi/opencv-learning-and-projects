import cv2

cam = cv2.VideoCapture(0)

fourcc = cv2.VideoWriter_fourcc(*'XVID')

out = cv2.VideoWriter("droneGri.avi",fourcc,30.0,(640,480))

while cam.isOpened():

    ret, frame = cam.read()

    if not ret:
        print("Kameradan görüntü alınamadı.")
        break

    out.write(frame)
    cv2.imshow("Kamera",frame)
    if cv2.waitKey(1) == ord("q"):
        print("Videodan ayrıldınız.")
        break
cam.release()
out.release()
cv2.destroyAllWindows()




















# cam = cv2.VideoCapture("dron.mp4")
# print(cam)
# while cam.isOpened():
#     ret, frame = cam.read()
#
#     frame = cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
#     if not ret:
#         print("Kameradan görüntü okunamıyor.")
#         break
#
#     cv2.imshow("goruntuq",frame)
#
#     if cv2.waitKey(1) & 0xFF == ord("q"):
#         print("Video kapatıldı.")
#         break
#
# cam.release()
# cv2.destroyAllWindows()
















# cam = cv2.VideoCapture(0)
#
#
# print(cam.get(3))
# print(cam.get(4))
#
# cam.set(3,1024)
# cam.set(4,1024)
#
#
#
# if not cam.isOpened():
#     print("Kamera tanınamadı.")
#     exit()
# while True:
#     ret, frame = cam.read()
#
#     frame = cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
#     if not ret:
#         print("Kameradan görüntü okunamıyor.")
#         break
#
#     cv2.imshow("image",frame)
#
#     if cv2.waitKey(1) & 0xFF == ord("q") :
#         print("Kamera kapatıldı.")
#         break
#
# cam.release()
# cv2.destroyAllWindows()