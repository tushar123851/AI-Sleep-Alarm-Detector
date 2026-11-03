
import cv2

from detector.camera import Camera
from detector.face_detector import FaceDetector


# Initialize camera and face detector
camera = Camera()
detector = FaceDetector()

try:
    while True:

        # Read webcam frame
        frame = camera.read_frame()

        if frame is None:
            print("Unable to read camera frame.")
            break

        # Detect facial landmarks
        results = detector.detect(frame)

        # Draw landmarks on frame
        frame = detector.draw_landmarks(frame, results)

        # Display detection status
        if results is not None:
            cv2.putText(
                frame,
                "Face Detected",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
            )
        else:
            cv2.putText(
                frame,
                "Face Not Detected",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 0, 255),
                2
            )

        # Show webcam
        cv2.imshow("AI Sleep Alarm - Face Detector", frame)

        # Press Q to exit
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

finally:
    camera.release()
    cv2.destroyAllWindows()
