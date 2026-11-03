
import cv2
from detector.camera import Camera

camera = Camera()

try:
    while True:
        frame = camera.read_frame()

        if frame is None:
            print("Unable to read frame from camera.")
            break

        cv2.imshow("AI Sleep Alarm Detector", frame)

        key = cv2.waitKey(1) & 0xFF

        if key == ord("q"):
            print("Camera stopped.")
            break

finally:
    camera.release()
    cv2.destroyAllWindows()
