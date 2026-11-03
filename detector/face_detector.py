
"""
=====================================================
AI Sleep Alarm Detector
Face Detection Module

Author: Tushar Vala
=====================================================
"""

import cv2
import mediapipe as mp
import numpy as np

from utils.config import (
    MAX_FACES,
    REFINE_LANDMARKS,
    MIN_DETECTION_CONFIDENCE,
    MIN_TRACKING_CONFIDENCE
)


class FaceDetector:
    """
    MediaPipe Face Mesh Detector

    Features:
    - Face detection
    - Facial landmark extraction
    - Pixel coordinate conversion
    - Face mesh visualization
    """

    def __init__(self):

        self.mp_face_mesh = mp.solutions.face_mesh

        self.face_mesh = self.mp_face_mesh.FaceMesh(
            max_num_faces=MAX_FACES,
            refine_landmarks=REFINE_LANDMARKS,
            min_detection_confidence=MIN_DETECTION_CONFIDENCE,
            min_tracking_confidence=MIN_TRACKING_CONFIDENCE
        )

        self.drawer = mp.solutions.drawing_utils

        self.draw_spec = self.drawer.DrawingSpec(
            color=(0, 255, 0),
            thickness=1,
            circle_radius=1
        )

        print("Face Detector Initialized Successfully")

    # ==========================================
    # DETECT FACE
    # ==========================================

    def detect(self, frame):

        if frame is None:
            return None

        rgb = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        results = self.face_mesh.process(rgb)

        return results

    # ==========================================
    # GET FACIAL LANDMARKS
    # ==========================================

    def get_landmarks(self, frame, results=None):

        if frame is None:
            return None

        # Reuse existing results when available
        if results is None:
            results = self.detect(frame)

        if results is None or not results.multi_face_landmarks:
            return None

        face = results.multi_face_landmarks[0]

        height, width, _ = frame.shape

        landmarks = []

        for landmark in face.landmark:

            x = int(landmark.x * width)
            y = int(landmark.y * height)

            landmarks.append((x, y))

        return np.asarray(landmarks, dtype=np.int32)

    # ==========================================
    # DRAW FACE LANDMARKS
    # ==========================================

    def draw_landmarks(self, frame, results):

        if frame is None:
            return frame

        if results is None or not results.multi_face_landmarks:
            return frame

        for face in results.multi_face_landmarks:

            self.drawer.draw_landmarks(
                image=frame,
                landmark_list=face,
                connections=self.mp_face_mesh.FACEMESH_TESSELATION,
                landmark_drawing_spec=self.draw_spec,
                connection_drawing_spec=self.draw_spec
            )

        return frame

    # ==========================================
    # FACE DETECTION STATUS
    # ==========================================

    def face_detected(self, frame, results=None):

        if results is None:
            results = self.detect(frame)

        return (
            results is not None
            and results.multi_face_landmarks is not None
            and len(results.multi_face_landmarks) > 0
        )

    # ==========================================
    # RELEASE RESOURCES
    # ==========================================

    def release(self):

        if self.face_mesh is not None:

            self.face_mesh.close()
            self.face_mesh = None

            print("Face Detector Released Successfully")
