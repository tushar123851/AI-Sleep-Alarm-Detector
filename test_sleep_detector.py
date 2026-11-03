
import cv2

from detector.camera import Camera
from detector.face_detector import FaceDetector
from detector.eye_detector import EyeDetector
from detector.sleep_detector import SleepDetector


# Initialize all components
camera = Camera()
face_detector = FaceDetector()
eye_detector = EyeDetector()
sleep_detector = SleepDetector()

try:
    while True:

        # Capture webcam frame
        frame = camera.read_frame()

        if frame is None:
            print("Unable to read camera frame.")
            break

        # Detect facial landmarks
        landmarks = face_detector.get_landmarks(frame)

        if landmarks is not None:

            # Draw eye landmarks
            eye_detector.draw_eyes(frame, landmarks)

            # Calculate EAR
            left_ear, right_ear, ear = eye_detector.calculate_ear(
                landmarks
            )

            # Update sleep detection
            status = sleep_detector.update(ear)

            # Get detection statistics
            stats = sleep_detector.get_statistics()

            # Set status color
            color = (0, 255, 0)

            if status == "SLEEPING":
                color = (0, 0, 255)

            # Display EAR
            cv2.putText(
                frame,
                f"EAR: {ear:.3f}",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                color,
                2
            )

            # Display status
            cv2.putText(
                frame,
                f"Status: {status}",
                (20, 80),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                color,
                2
            )

            # Display blink count
            cv2.putText(
                frame,
                f"Blinks: {stats['blink_count']}",
                (20, 120),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (255, 255, 0),
                2
            )

            # Display sleep events
            cv2.putText(
                frame,
                f"Sleep Events: {stats['sleep_events']}",
                (20, 160),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (255, 255, 0),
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
        cv2.imshow("AI Sleep Alarm Detector", frame)

        # Press Q to exit
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

finally:
    camera.release()
    cv2.destroyAllWindows()
