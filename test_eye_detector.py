
import cv2

from detector.camera import Camera
from detector.face_detector import FaceDetector
from detector.eye_detector import EyeDetector


camera = Camera()
face_detector = FaceDetector()
eye_detector = EyeDetector()

try:
    while True:

        # Capture webcam frame
        frame = camera.read_frame()

        if frame is None:
            print("Camera frame not available.")
            break

        # Detect facial landmarks
        landmarks = face_detector.get_landmarks(frame)

        if landmarks is not None:

            # Draw eye landmarks
            eye_detector.draw_eyes(frame, landmarks)

            # Calculate Eye Aspect Ratio
            left, right, avg = eye_detector.calculate_ear(landmarks)

            # Display EAR values
            cv2.putText(
                frame,
                f"Left EAR: {left:.3f}",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2
            )

            cv2.putText(
                frame,
                f"Right EAR: {right:.3f}",
                (20, 75),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2
            )

            cv2.putText(
                frame,
                f"Average EAR: {avg:.3f}",
                (20, 110),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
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

        # Display webcam
        cv2.imshow("AI Sleep Alarm - Eye Detector", frame)

        # Press Q to exit
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

finally:
    camera.release()
    cv2.destroyAllWindows()
