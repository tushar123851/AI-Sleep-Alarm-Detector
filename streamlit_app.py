
import base64
import threading
import time
from pathlib import Path

import av
import cv2
import numpy as np
import streamlit as st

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

ALARM_FILE = (
    BASE_DIR / "static" / "audio" / "alarm.mp3"
)


# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>
.main-title {
    font-size: 38px;
    font-weight: 800;
    text-align: center;
}
.subtitle {
    text-align: center;
    font-size: 19px;
    color: gray;
}
</style>
""", unsafe_allow_html=True)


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

    # ======================================
    # PROCESS WEBCAM FRAME
    # ======================================

    def recv(self, frame):

        image = frame.to_ndarray(format="bgr24")

        # Mirror webcam
        image = cv2.flip(image, 1)

        with self.lock:
            enabled = self.enabled

        if not enabled:

            cv2.putText(
                image,
                "DETECTION STOPPED",
                (20, 45),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.9,
                (0, 165, 255),
                2
            )

            return av.VideoFrame.from_ndarray(
                image,
                format="bgr24"
            )

        try:

            # 1. FACE DETECTION

            results = self.face_detector.detect(image)

            if (
                results is None
                or not results.multi_face_landmarks
            ):

                self.update_stats(
                    status="NO FACE",
                    ear=0.0,
                    left_ear=0.0,
                    right_ear=0.0,
                    alarm="OFF"
                )

                self.previous_status = "NO FACE"

                cv2.putText(
                    image,
                    "FACE NOT DETECTED",
                    (20, 45),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.9,
                    (0, 0, 255),
                    2
                )

                return av.VideoFrame.from_ndarray(
                    image,
                    format="bgr24"
                )

            # 2. DRAW FACE MESH

            self.face_detector.draw_landmarks(
                image,
                results
            )

            # 3. EXTRACT LANDMARKS

            face = results.multi_face_landmarks[0]

            height, width, _ = image.shape

            landmarks = np.array([
                (
                    int(point.x * width),
                    int(point.y * height)
                )
                for point in face.landmark
            ], dtype=np.int32)

            # 4. EYE LANDMARKS

            self.eye_detector.draw_eyes(
                image,
                landmarks
            )

            # 5. CALCULATE EAR

            left_ear, right_ear, ear = (
                self.eye_detector.calculate_ear(
                    landmarks
                )
            )

            # 6. SLEEP DETECTION

            status = self.sleep_detector.update(ear)

            detector_stats = (
                self.sleep_detector.get_statistics()
            )

            # 7. ALARM STATUS

            alarm_status = (
                "ON"
                if status == "SLEEPING"
                else "OFF"
            )

            # 8. LOG NEW SLEEP EVENT

            if (
                status == "SLEEPING"
                and self.previous_status != "SLEEPING"
            ):

                try:

                    self.logger.log(
                        ear=ear,
                        status=status,
                        blink_count=detector_stats["blink_count"],
                        sleep_events=detector_stats["sleep_events"],
                        alarm="YES"
                    )

                except Exception as error:
                    print("Logger Error:", error)

            self.previous_status = status

            # 9. UPDATE DASHBOARD STATISTICS

            self.update_stats(
                status=status,
                ear=round(float(ear), 3),
                left_ear=round(float(left_ear), 3),
                right_ear=round(float(right_ear), 3),
                blink_count=detector_stats["blink_count"],
                sleep_events=detector_stats["sleep_events"],
                alarm=alarm_status
            )

            # 10. DRAW DETECTION INFORMATION

            color = (
                (0, 0, 255)
                if status == "SLEEPING"
                else (0, 255, 0)
            )

            display_lines = [
                f"Status: {status}",
                f"EAR: {ear:.3f}",
                f"Left EAR: {left_ear:.3f}",
                f"Right EAR: {right_ear:.3f}",
                f"Blinks: {detector_stats['blink_count']}",
                f"Sleep Events: {detector_stats['sleep_events']}",
                f"Alarm: {alarm_status}"
            ]

            for index, line in enumerate(display_lines):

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

            print("Frame Processing Error:", error)

            self.update_stats(
                status="ERROR",
                alarm="OFF"
            )

        return av.VideoFrame.from_ndarray(
            image,
            format="bgr24"
        )

    # ======================================
    # UPDATE STATISTICS
    # ======================================

    def update_stats(self, **kwargs):

        with self.lock:
            self.stats.update(kwargs)

    # ======================================
    # GET STATISTICS
    # ======================================

    def get_stats(self):

        with self.lock:
            return self.stats.copy()

    # ======================================
    # ENABLE / DISABLE DETECTION
    # ======================================

    def set_enabled(self, enabled):

        with self.lock:

            self.enabled = enabled

            if not enabled:
                self.stats["status"] = "STOPPED"
                self.stats["alarm"] = "OFF"

    # ======================================
    # RESET STATISTICS
    # ======================================

    def reset(self):

        self.sleep_detector.reset()

        with self.lock:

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

    # ======================================
    # RELEASE RESOURCES
    # ======================================

    def __del__(self):

        try:
            self.face_detector.release()
        except Exception:
            pass


# ==========================================
# APPLICATION HEADER
# ==========================================

st.markdown(
    '<div class="main-title">😴 AI Sleep Alarm Detector</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Real-Time Drowsiness Detection Using Computer Vision'
    '</div>',
    unsafe_allow_html=True
)

st.write("")

st.info(
    "Allow webcam access to start. "
    "Keep your face visible and look toward the camera."
)


# ==========================================
# ALARM SOUND PERMISSION
# ==========================================

st.subheader("🔊 Alarm Settings")

sound_enabled = st.toggle(
    "Enable browser alarm sound",
    value=True,
    help="Allow the application to play the alarm when prolonged eye closure is detected."
)


# ==========================================
# WEBRTC WEBCAM
# ==========================================

ctx = webrtc_streamer(

    key="sleep-detector",

    video_processor_factory=SleepDetectionProcessor,

    media_stream_constraints={
        "video": True,
        "audio": False
    },

    async_processing=True,

    rtc_configuration={
        "iceServers": [
            {
                "urls": [
                    "stun:stun.l.google.com:19302"
                ]
            }
        ]
    }
)


# ==========================================
# LIVE DASHBOARD
# ==========================================

@st.fragment(run_every="1s")
def live_dashboard():

    processor = ctx.video_processor

    if processor is None:

        st.warning(
            "Start your webcam to begin sleep detection."
        )

        return

    stats = processor.get_stats()

    st.divider()

    st.subheader("📊 Live Detection Dashboard")

    # KPI CARDS

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Detection Status",
            stats["status"]
        )

    with col2:
        st.metric(
            "Eye Aspect Ratio",
            f'{stats["ear"]:.3f}'
        )

    with col3:
        st.metric(
            "Alarm Status",
            stats["alarm"]
        )

    col4, col5 = st.columns(2)

    with col4:
        st.metric(
            "Blink Count",
            stats["blink_count"]
        )

    with col5:
        st.metric(
            "Sleep Events",
            stats["sleep_events"]
        )

    st.caption(
        f'Left EAR: {stats["left_ear"]:.3f} | '
        f'Right EAR: {stats["right_ear"]:.3f}'
    )

    # ======================================
    # DETECTION CONTROLS
    # ======================================

    st.divider()

    st.subheader("⚙️ Detection Controls")

    col_a, col_b = st.columns(2)

    with col_a:

        detection_enabled = st.toggle(
            "Enable Sleep Detection",
            value=True,
            key="detection_enabled"
        )

        processor.set_enabled(
            detection_enabled
        )

    with col_b:

        if st.button(
            "🔄 Reset Statistics",
            use_container_width=True
        ):

            processor.reset()
            st.rerun()

    # ======================================
    # ALARM ALERT
    # ======================================

    alarm_active = (
        stats["alarm"] == "ON"
        and detection_enabled
    )

    if alarm_active:

        st.error(
            "🚨 WARNING! Possible prolonged eye closure detected!"
        )

        if sound_enabled:

            if ALARM_FILE.exists():

                st.audio(
                    ALARM_FILE.read_bytes(),
                    format="audio/mp3",
                    autoplay=True,
                    loop=True
                )

            else:

                st.warning(
                    "Alarm file not found. "
                    "Check static/audio/alarm.mp3"
                )

        else:

            st.warning(
                "Alarm sound is disabled. "
                "Enable it in Alarm Settings."
            )

    else:

        st.success(
            "You appear to be awake."
        )


# ==========================================
# DISPLAY DASHBOARD
# ==========================================

live_dashboard()


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "Developed by Tushar Vala | "
    "Python • OpenCV • MediaPipe • Streamlit"
)
