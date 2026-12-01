
import base64
import threading
import time
from pathlib import Path

import av
import cv2
import numpy as np
import streamlit as st
import streamlit.components.v1 as components
from streamlit_webrtc import VideoProcessorBase, webrtc_streamer

from detector.face_detector import FaceDetector
from detector.eye_detector import EyeDetector
from detector.sleep_detector import SleepDetector
from utils.logger import SleepLogger


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI Sleep Alarm Detector",
    page_icon="😴",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent
ALARM_FILE = BASE_DIR / "static" / "audio" / "alarm.mp3"


# ==========================================
# VIDEO PROCESSOR
# ==========================================

class SleepDetectionProcessor(VideoProcessorBase):

    def __init__(self):
        self.face_detector = FaceDetector()
        self.eye_detector = EyeDetector()
        self.sleep_detector = SleepDetector()
        self.logger = SleepLogger()

        self.lock = threading.Lock()
        self.enabled = True
        self.previous_status = "AWAKE"

        self.stats = {
            "status": "WAITING",
            "ear": 0.0,
            "left_ear": 0.0,
            "right_ear": 0.0,
            "blink_count": 0,
            "sleep_events": 0,
            "alarm": "OFF",
            "camera": "Connected"
        }

    def recv(self, frame):

        image = frame.to_ndarray(format="bgr24")
        image = cv2.flip(image, 1)

        with self.lock:
            enabled = self.enabled

        if not enabled:
            cv2.putText(
                image,
                "DETECTION PAUSED",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.9,
                (0, 165, 255),
                2
            )
            return av.VideoFrame.from_ndarray(
                image, format="bgr24"
            )

        try:
            # Face detection
            results = self.face_detector.detect(image)

            if (
                results is None
                or not results.multi_face_landmarks
            ):
                self.update_stats(
                    status="NO FACE",
                    ear=0.0,
                    alarm="OFF"
                )

                self.previous_status = "NO FACE"

                cv2.putText(
                    image,
                    "FACE NOT DETECTED",
                    (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.9,
                    (0, 0, 255),
                    2
                )

                return av.VideoFrame.from_ndarray(
                    image, format="bgr24"
                )

            # Draw face mesh
            self.face_detector.draw_landmarks(
                image, results
            )

            # Extract landmarks
            face = results.multi_face_landmarks[0]
            height, width, _ = image.shape

            landmarks = np.array([
                (
                    int(point.x * width),
                    int(point.y * height)
                )
                for point in face.landmark
            ], dtype=np.int32)

            # Eye detection
            self.eye_detector.draw_eyes(
                image, landmarks
            )

            left_ear, right_ear, ear = (
                self.eye_detector.calculate_ear(
                    landmarks
                )
            )

            # Sleep detection
            status = self.sleep_detector.update(ear)
            stats = self.sleep_detector.get_statistics()

            alarm_status = (
                "ON" if status == "SLEEPING" else "OFF"
            )

            # Log new sleep event
            if (
                status == "SLEEPING"
                and self.previous_status != "SLEEPING"
            ):
                try:
                    self.logger.log(
                        ear=ear,
                        status=status,
                        blink_count=stats["blink_count"],
                        sleep_events=stats["sleep_events"],
                        alarm="YES"
                    )
                except Exception as error:
                    print("Logger error:", error)

            self.previous_status = status

            self.update_stats(
                status=status,
                ear=ear,
                left_ear=left_ear,
                right_ear=right_ear,
                blink_count=stats["blink_count"],
                sleep_events=stats["sleep_events"],
                alarm=alarm_status
            )

            # Draw detection information
            color = (
                (0, 0, 255)
                if status == "SLEEPING"
                else (0, 255, 0)
            )

            lines = [
                f"Status: {status}",
                f"EAR: {ear:.3f}",
                f"Left EAR: {left_ear:.3f}",
                f"Right EAR: {right_ear:.3f}",
                f"Blinks: {stats['blink_count']}",
                f"Sleep Events: {stats['sleep_events']}",
                f"Alarm: {alarm_status}"
            ]

            for index, line in enumerate(lines):
                cv2.putText(
                    image,
                    line,
                    (20, 35 + index * 35),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.65,
                    color if index == 0 else (255, 255, 0),
                    2
                )

        except Exception as error:
            print("Detection error:", error)
            self.update_stats(
                status="ERROR",
                alarm="OFF"
            )

        return av.VideoFrame.from_ndarray(
            image, format="bgr24"
        )

    def update_stats(self, **kwargs):
        with self.lock:
            self.stats.update(kwargs)

    def get_stats(self):
        with self.lock:
            return self.stats.copy()

    def set_enabled(self, enabled):
        with self.lock:
            self.enabled = enabled

    def reset(self):
        with self.lock:
            self.sleep_detector.reset()
            self.previous_status = "AWAKE"
            self.stats.update({
                "status": "AWAKE",
                "ear": 0.0,
                "left_ear": 0.0,
                "right_ear": 0.0,
                "blink_count": 0,
                "sleep_events": 0,
                "alarm": "OFF"
            })

    def __del__(self):
        try:
            self.face_detector.release()
        except Exception:
            pass


# ==========================================
# DASHBOARD HEADER
# ==========================================

st.title("😴 AI Sleep Alarm Detector")

st.markdown(
    "### Real-Time Drowsiness Detection Using Computer Vision"
)

st.info(
    "Allow webcam access to start. Keep your face visible "
    "and look toward the camera."
)

# ==========================================
# WEBCAM
# ==========================================

ctx = webrtc_streamer(
    key="sleep-detector",
    video_processor_factory=SleepDetectionProcessor,
    media_stream_constraints={
        "video": True,
        "audio": False
    },
    async_processing=True
)

# ==========================================
# DETECTION DASHBOARD
# ==========================================

processor = ctx.video_processor

if processor is not None:

    st.divider()
    st.subheader("📊 Live Detection Dashboard")

    stats = processor.get_stats()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Detection Status", stats["status"])

    with col2:
        st.metric("Eye Aspect Ratio", f'{stats["ear"]:.3f}')

    with col3:
        st.metric("Alarm", stats["alarm"])

    col4, col5 = st.columns(2)

    with col4:
        st.metric("Blink Count", stats["blink_count"])

    with col5:
        st.metric("Sleep Events", stats["sleep_events"])

    st.caption(
        f'Left EAR: {stats["left_ear"]:.3f} | '
        f'Right EAR: {stats["right_ear"]:.3f}'
    )

    # Detection controls
    st.divider()
    st.subheader("⚙️ Detection Controls")

    col_a, col_b = st.columns(2)

    with col_a:
        detection_enabled = st.toggle(
            "Enable Sleep Detection",
            value=True
        )
        processor.set_enabled(detection_enabled)

    with col_b:
        if st.button("🔄 Reset Statistics"):
            processor.reset()
            st.rerun()

    # ======================================
    # BROWSER ALARM SOUND
    # ======================================

    if stats["alarm"] == "ON":

        st.error(
            "⚠️ Possible prolonged eye closure detected!"
        )

        if ALARM_FILE.exists():

            audio_data = base64.b64encode(
                ALARM_FILE.read_bytes()
            ).decode("utf-8")

            components.html(
                f"""
                <audio autoplay loop>
                    <source
                        src="data:audio/mpeg;base64,{audio_data}"
                        type="audio/mpeg">
                </audio>
                """,
                height=0
            )

        else:
            st.warning(
                "Alarm sound file not found. "
                "Please add static/audio/alarm.mp3."
            )

    else:
        st.success("You appear to be awake.")

else:
    st.warning(
        "Start the webcam using the Start button above "
        "to begin detection."
    )


# ==========================================
# FOOTER
# ==========================================sssssss

st.divider()

st.caption(
    "Developed by Tushar Vala | "
    "Python • OpenCV • MediaPipe • Streamlit"
)
