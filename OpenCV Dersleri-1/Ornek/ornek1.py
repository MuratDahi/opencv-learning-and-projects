import cv2
import numpy as np
import time

# Amaç video üzerinden bantdan geçen ürün sayısını bulmak



cam = cv2.VideoCapture("Ders_Video.mp4")
cv2.namedWindow("pencere",cv2.WINDOW_NORMAL)
fps = cam.get(cv2.CAP_PROP_FPS)
height = int(cam.get(cv2.CAP_PROP_FRAME_HEIGHT))
width = int(cam.get(cv2.CAP_PROP_FRAME_WIDTH))
fourcc = cv2.VideoWriter_fourcc(*'XVID')
out = cv2.VideoWriter("../../OpenCV Dersleri-2/vardiya_kaydi.avi", fourcc, fps, (width, height))
count = 0
object_present = False
last_time = 0
current_ppm = 0


roi_x1, roi_y1 = 700, 350
roi_x2, roi_y2 = 1200, 900
point_x, point_y = 950, 625

while True :
    ret,frame = cam.read()

    if not ret :
        print("Video sonlandı.")
        break
    islenecek_resim = frame[roi_y1:roi_y2, roi_x1:roi_x2]

    gri = cv2.cvtColor(islenecek_resim, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gri, (5, 5), 0)

    _, maske = cv2.threshold(blur, 110, 255, cv2.THRESH_BINARY)

    kernel = np.ones((5, 5), np.uint8)
    maske = cv2.morphologyEx(maske, cv2.MORPH_CLOSE, kernel)
    konturlar, hiyerarsi = cv2.findContours(maske, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    for kontur in konturlar:
        cv2.drawContours(maske, [kontur], 0, (255), thickness=cv2.FILLED)

    roi_x = point_x - roi_x1
    roi_y = point_y - roi_y1

    if 0 <= roi_x < maske.shape[1] and 0 <= roi_y < maske.shape[0]:
        kontrol_alani = maske[roi_y - 2:roi_y + 2, roi_x - 2:roi_x + 2]
        pixel_degeri = np.mean(kontrol_alani)
        if pixel_degeri > 127 and not object_present:
            count += 1
            object_present = True
            simdi = time.time()
            if last_time != 0:
                gecen_sure = simdi - last_time
                if gecen_sure > 0:
                    current_ppm = round(60 / gecen_sure, 1)
            last_time = simdi
        elif pixel_degeri <= 127:
            object_present = False

    cv2.putText(frame, 'SISTEM AKTIF', (50, 100), cv2.FONT_HERSHEY_COMPLEX, 2, (0, 155, 255), 2)
    cv2.circle(frame, (point_x, point_y), 10, (0, 0, 255), -1)  # Kırmızı sayım noktası
    cv2.rectangle(frame, (roi_x1, roi_y1), (roi_x2, roi_y2), (255, 0, 0), 5)  # Mavi ROI kutusu
    cv2.putText(frame, f"URUN SAYISI: {count}", (50, 180), cv2.FONT_HERSHEY_COMPLEX, 1.5, (0, 255, 0), 3)
    cv2.putText(frame, f"HIZ: {int(current_ppm)} urun/dakika", (50, 260), cv2.FONT_HERSHEY_COMPLEX, 1.2, (255, 255, 0), 2)
    cv2.imshow("pencere", frame)
    cv2.imshow("Maske", maske)

    out.write(frame)

    if cv2.waitKey(33) & 0xFF == ord("q"):
        break

out.release()
cam.release()
cv2.destroyAllWindows()

