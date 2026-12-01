import cv2
import dlib
import numpy as np


def main():
    # Dlib yüz tespit aracını yükle
    detector = dlib.get_frontal_face_detector()

    # Kamera ve video kayıt ayarları
    frame_width, frame_height = 640, 480
    frame_rate = 20.0
    fourcc = cv2.VideoWriter_fourcc(*"XVID")
    video_writer = cv2.VideoWriter(
        "cikti.avi", fourcc, frame_rate, (frame_width, frame_height)
    )

    # Ekranın ortasındaki hedef çerçeve (ROI) boyutları
    box_width, box_height = 200, 200
    box_x = (frame_width - box_width) // 2
    box_y = (frame_height - box_height) // 2

    cap = cv2.VideoCapture(0)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, frame_width)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, frame_height)

    if not cap.isOpened():
        print("Hata: Kamera başlatılamadı.")
        return

    recording = False

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = detector(gray)

        # Hedef bölgeyi (yeşil çerçeve) çiz
        cv2.rectangle(
            frame,
            (box_x, box_y),
            (box_x + box_width, box_y + box_height),
            (0, 255, 0),
            2,
        )

        face_in_zone = False

        for face in faces:
            x, y, w, h = face.left(), face.top(), face.width(), face.height()
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0, 255), 2)

            face_center_x = x + w // 2
            face_center_y = y + h // 2

            # Yüz merkezinin hedef çerçeve içinde olup olmadığını kontrol et
            if (
                box_x < face_center_x < box_x + box_width
                and box_y < face_center_y < box_y + box_height
            ):
                face_in_zone = True

        if face_in_zone:
            if not recording:
                print("Kayda başlandı!")
                recording = True
            video_writer.write(frame)
            cv2.putText(
                frame,
                "KAYIT AKTIF",
                (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 0, 255),
                2,
            )
        else:
            if recording:
                print("Kayıt durduruldu.")
                recording = False

        cv2.imshow("Yuz Tespiti ve Otomatik Kayit", frame)

        # 'q' tuşuna basıldığında çık
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    video_writer.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
