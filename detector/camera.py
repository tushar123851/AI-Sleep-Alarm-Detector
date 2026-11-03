
"""
=====================================================
AI Sleep Alarm Detector
Camera Module

Author: Tushar Vala
=====================================================
"""

import cv2

from utils.config import (
    CAMERA_INDEX,
    FRAME_WIDTH,
    FRAME_HEIGHT,
    FPS
)


class Camera:
    """
    Handles webcam initialization and frame capture.
    """

    def __init__(self):

        # Initialize webcam
        self.cap = cv2.VideoCapture(CAMERA_INDEX)

        if not self.cap.isOpened():
            self.cap.release()
            raise RuntimeError("Unable to access webcam.")

        # Configure camera properties
        self.cap.set(
            cv2.CAP_PROP_FRAME_WIDTH,
            FRAME_WIDTH
        )

        self.cap.set(
            cv2.CAP_PROP_FRAME_HEIGHT,
            FRAME_HEIGHT
        )

        self.cap.set(
            cv2.CAP_PROP_FPS,
            FPS
        )

        print("Camera Initialized Successfully")

    # ==========================================
    # READ FRAME
    # ==========================================

    def read_frame(self):

        if not self.cap.isOpened():
            return None

        success, frame = self.cap.read()

        if not success or frame is None:
            return None

        # Mirror webcam image
        frame = cv2.flip(frame, 1)

        return frame

    # ==========================================
    # GET RESOLUTION
    # ==========================================

    def get_resolution(self):

        width = int(
            self.cap.get(cv2.CAP_PROP_FRAME_WIDTH)
        )

        height = int(
            self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
        )

        return width, height

    # ==========================================
    # GET FPS
    # ==========================================

    def get_fps(self):

        return self.cap.get(cv2.CAP_PROP_FPS)

    # ==========================================
    # CAMERA STATUS
    # ==========================================

    def is_open(self):

        return self.cap.isOpened()

    # ==========================================
    # RELEASE CAMERA
    # ==========================================

    def release(self):

        if self.cap is not None and self.cap.isOpened():

            self.cap.release()

            print("Camera Released Successfully")

    # ==========================================
    # DESTRUCTOR
    # ==========================================

    def __del__(self):

        try:
            self.release()

        except Exception:
            pass
