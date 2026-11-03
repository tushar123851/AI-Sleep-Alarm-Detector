
"""
=====================================================
AI Sleep Alarm Detector
Eye Detection Module

Author: Tushar Vala
=====================================================
"""

import cv2
import numpy as np


class EyeDetector:
    """
    Calculates Eye Aspect Ratio (EAR)
    and visualizes eye landmarks.
    """

    LEFT_EYE = [362, 385, 387, 263, 373, 380]
    RIGHT_EYE = [33, 160, 158, 133, 153, 144]

    def __init__(self):
        pass

    # ==========================================
    # EUCLIDEAN DISTANCE
    # ==========================================

    @staticmethod
    def euclidean_distance(point1, point2):

        return np.linalg.norm(
            np.asarray(point1, dtype=float) -
            np.asarray(point2, dtype=float)
        )

    # ==========================================
    # EYE ASPECT RATIO
    # ==========================================

    def eye_aspect_ratio(self, eye):

        eye = np.asarray(eye, dtype=float)

        if eye.shape != (6, 2):
            raise ValueError(
                "Eye landmarks must contain 6 points with x and y coordinates."
            )

        A = self.euclidean_distance(eye[1], eye[5])
        B = self.euclidean_distance(eye[2], eye[4])
        C = self.euclidean_distance(eye[0], eye[3])

        if C == 0:
            return 0.0

        ear = (A + B) / (2.0 * C)

        return float(ear)

    # ==========================================
    # CALCULATE BOTH EYES EAR
    # ==========================================

    def calculate_ear(self, landmarks):

        landmarks = np.asarray(landmarks)

        if landmarks.ndim != 2 or landmarks.shape[1] < 2:
            raise ValueError("Invalid facial landmarks.")

        if len(landmarks) <= max(self.LEFT_EYE + self.RIGHT_EYE):
            raise ValueError("Insufficient facial landmarks.")

        left_eye = landmarks[self.LEFT_EYE, :2]
        right_eye = landmarks[self.RIGHT_EYE, :2]

        left_ear = self.eye_aspect_ratio(left_eye)
        right_ear = self.eye_aspect_ratio(right_eye)

        average_ear = (left_ear + right_ear) / 2.0

        return left_ear, right_ear, average_ear

    # ==========================================
    # DRAW EYE LANDMARKS
    # ==========================================

    def draw_eyes(self, frame, landmarks):

        landmarks = np.asarray(landmarks)

        if landmarks.ndim != 2 or landmarks.shape[1] < 2:
            return frame

        for eye_indices in [self.LEFT_EYE, self.RIGHT_EYE]:

            points = landmarks[eye_indices, :2].astype(np.int32)

            # Draw eye contour
            cv2.polylines(
                frame,
                [points.reshape((-1, 1, 2))],
                True,
                (0, 255, 0),
                1
            )

            # Draw eye points
            for point in points:

                cv2.circle(
                    frame,
                    tuple(point),
                    2,
                    (0, 0, 255),
                    -1
                )

        return frame
