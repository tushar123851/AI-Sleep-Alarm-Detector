
"""
=====================================================
AI Sleep Alarm Detector
Main FastAPI Application

Author  : Tushar Vala
Version : 2.0.0
=====================================================
"""

import os
import cv2
import time
import numpy as np

from threading import Lock, Thread, Event
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.responses import (
    HTMLResponse,
    StreamingResponse,
    JSONResponse
)

from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from detector.camera import Camera
from detector.face_detector import FaceDetector
from detector.eye_detector import EyeDetector
from detector.sleep_detector import SleepDetector
from detector.alarm import Alarm

from utils.logger import SleepLogger
from utils.config import APP_NAME, VERSION


# =====================================================
# PROJECT PATHS
# =====================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

STATIC_DIR = os.path.join(BASE_DIR, "static")
TEMPLATE_DIR = os.path.join(BASE_DIR, "templates")


# =====================================================
# APPLICATION OBJECTS
# =====================================================

camera = Camera()

face_detector = FaceDetector()

eye_detector = EyeDetector()

sleep_detector = SleepDetector()

alarm = Alarm()

logger = SleepLogger()


# =====================================================
# THREAD LOCKS
# =====================================================

frame_lock = Lock()

statistics_lock = Lock()

camera_lock = Lock()

alarm_lock = Lock()

control_lock = Lock()


# =====================================================
# GLOBAL VARIABLES
# =====================================================

stop_event = Event()

worker_thread = None

detection_running = True

camera_connected = False

previous_status = "AWAKE"

fps = 0.0

previous_time = time.time()

start_time = time.time()


# =====================================================
# INITIAL FRAME
# =====================================================

current_frame = np.zeros(
    (480, 640, 3),
    dtype=np.uint8
)

cv2.putText(
    current_frame,
    "Starting Camera...",
    (100, 240),
    cv2.FONT_HERSHEY_SIMPLEX,
    1,
    (255, 255, 255),
    2
)


# =====================================================
# STATISTICS
# =====================================================

statistics = {

    "status": "AWAKE",

    "ear": 0.0,

    "blink_count": 0,

    "sleep_events": 0,

    "alarm": "OFF",

    "running_time": 0,

    "fps": 0.0,

    "camera": "Disconnected"

}


# =====================================================
# CAMERA STATUS
# =====================================================

def update_camera_status(status):

    global camera_connected

    camera_connected = bool(status)

    with statistics_lock:

        statistics["camera"] = (
            "Connected"
            if camera_connected
            else "Disconnected"
        )


# =====================================================
# STATISTICS RESET HELPER
# =====================================================

def update_status(status, alarm_status="OFF"):

    with statistics_lock:

        statistics["status"] = status

        statistics["alarm"] = alarm_status


# =====================================================
# ALARM CONTROL
# =====================================================

def stop_alarm():

    with alarm_lock:

        try:

            if alarm is not None:
                alarm.stop()

        except Exception as error:

            print("Alarm Stop Error:", error)


def start_alarm():

    with alarm_lock:

        try:

            if alarm is not None:

                if not alarm.status()["playing"]:
                    alarm.play()

        except Exception as error:

            print("Alarm Play Error:", error)


def get_alarm_status():

    try:

        return bool(alarm.status()["playing"])

    except Exception:

        return False


# =====================================================
# DRAW TEXT HELPER
# =====================================================

def draw_text(
    frame,
    text,
    position,
    color=(255, 255, 255),
    scale=0.8,
    thickness=2
):

    cv2.putText(
        frame,
        str(text),
        position,
        cv2.FONT_HERSHEY_SIMPLEX,
        scale,
        color,
        thickness,
        cv2.LINE_AA
    )


# =====================================================
# FRAME PROCESSING
# =====================================================

def process_frame(frame):

    global previous_status

    try:

        # -----------------------------------------
        # 1. FACE DETECTION
        # -----------------------------------------

        results = face_detector.detect(frame)

        if not results.multi_face_landmarks:

            draw_text(
                frame,
                "FACE NOT DETECTED",
                (20, 45),
                (0, 0, 255),
                0.9
            )

            stop_alarm()

            previous_status = "NO FACE"

            with statistics_lock:

                statistics["status"] = "NO FACE"

                statistics["ear"] = 0.0

                statistics["alarm"] = "OFF"

            return frame

        # -----------------------------------------
        # 2. DRAW FULL FACE MESH
        # -----------------------------------------

        face_detector.draw_landmarks(
            frame,
            results
        )

        # -----------------------------------------
        # 3. EXTRACT FACE LANDMARKS
        # -----------------------------------------

        face = results.multi_face_landmarks[0]

        height, width, _ = frame.shape

        landmarks = np.array(
            [
                (
                    int(point.x * width),
                    int(point.y * height)
                )
                for point in face.landmark
            ],
            dtype=np.int32
        )

        # -----------------------------------------
        # 4. DRAW EYE LANDMARKS
        # -----------------------------------------

        eye_detector.draw_eyes(
            frame,
            landmarks
        )

        # -----------------------------------------
        # 5. CALCULATE EAR
        # -----------------------------------------

        left_ear, right_ear, ear = (
            eye_detector.calculate_ear(landmarks)
        )

        # -----------------------------------------
        # 6. SLEEP DETECTION
        # -----------------------------------------

        status = sleep_detector.update(ear)

        stats = sleep_detector.get_statistics()

        # -----------------------------------------
        # 7. ALARM CONTROL
        # -----------------------------------------

        if status == "SLEEPING":

            start_alarm()

        else:

            stop_alarm()

        alarm_playing = get_alarm_status()

        # -----------------------------------------
        # 8. LOG SLEEP EVENT
        # -----------------------------------------

        if (
            status == "SLEEPING"
            and previous_status != "SLEEPING"
        ):

            try:

                logger.log(

                    ear=ear,

                    status=status,

                    blink_count=stats["blink_count"],

                    sleep_events=stats["sleep_events"],

                    alarm="YES"

                )

            except Exception as error:

                print("Logger Error:", error)

        previous_status = status

        # -----------------------------------------
        # 9. UPDATE STATISTICS
        # -----------------------------------------

        with statistics_lock:

            statistics["status"] = status

            statistics["ear"] = round(
                float(ear), 3
            )

            statistics["blink_count"] = int(
                stats["blink_count"]
            )

            statistics["sleep_events"] = int(
                stats["sleep_events"]
            )

            statistics["running_time"] = int(
                time.time() - start_time
            )

            statistics["alarm"] = (
                "ON"
                if alarm_playing
                else "OFF"
            )

        # -----------------------------------------
        # 10. DISPLAY COLORS
        # -----------------------------------------

        color = (

            (0, 0, 255)
            if status == "SLEEPING"
            else (0, 255, 0)

        )

        # -----------------------------------------
        # 11. DISPLAY EAR
        # -----------------------------------------

        draw_text(
            frame,
            f"EAR: {ear:.3f}",
            (20, 40),
            color
        )

        # -----------------------------------------
        # 12. DISPLAY LEFT AND RIGHT EAR
        # -----------------------------------------

        draw_text(
            frame,
            f"Left EAR: {left_ear:.3f}",
            (20, 75),
            (255, 255, 0),
            0.6
        )

        draw_text(
            frame,
            f"Right EAR: {right_ear:.3f}",
            (20, 105),
            (255, 255, 0),
            0.6
        )

        # -----------------------------------------
        # 13. DISPLAY STATUS
        # -----------------------------------------

        draw_text(
            frame,
            f"Status: {status}",
            (20, 145),
            color
        )

        # -----------------------------------------
        # 14. DISPLAY BLINK COUNT
        # -----------------------------------------

        draw_text(
            frame,
            f"Blinks: {stats['blink_count']}",
            (20, 185),
            (255, 255, 0)
        )

        # -----------------------------------------
        # 15. DISPLAY SLEEP EVENTS
        # -----------------------------------------

        draw_text(
            frame,
            f"Sleep Events: {stats['sleep_events']}",
            (20, 225),
            (255, 255, 0)
        )

        # -----------------------------------------
        # 16. DISPLAY ALARM STATUS
        # -----------------------------------------

        draw_text(
            frame,
            f"Alarm: {'ON' if alarm_playing else 'OFF'}",
            (20, 265),
            (0, 255, 255)
        )

        return frame

    except Exception as error:

        print("Frame Processing Error:", error)

        stop_alarm()

        previous_status = "ERROR"

        update_status("ERROR", "OFF")

        draw_text(
            frame,
            "PROCESSING ERROR",
            (20, 45),
            (0, 0, 255),
            0.9
        )

        return frame


# =====================================================
# CAMERA WORKER
# =====================================================

def camera_worker():

    global current_frame

    global fps

    global previous_time

    print("Camera Worker Started")

    while not stop_event.is_set():

        try:

            # -------------------------------------
            # 1. READ CAMERA
            # -------------------------------------

            with camera_lock:

                frame = camera.read_frame()

            if frame is None:

                update_camera_status(False)

                error_frame = np.zeros(
                    (480, 640, 3),
                    dtype=np.uint8
                )

                draw_text(
                    error_frame,
                    "CAMERA DISCONNECTED",
                    (100, 240),
                    (0, 0, 255),
                    0.9
                )

                with frame_lock:

                    current_frame = error_frame.copy()

                stop_alarm()

                update_status("NO CAMERA", "OFF")

                time.sleep(0.1)

                continue

            update_camera_status(True)

            # -------------------------------------
            # 2. CHECK DETECTION STATE
            # -------------------------------------

            with control_lock:

                is_running = detection_running

            if is_running:

                # PROCESS FRAME

                frame = process_frame(frame)

            else:

                # DETECTION STOPPED

                stop_alarm()

                draw_text(
                    frame,
                    "DETECTION STOPPED",
                    (20, 45),
                    (0, 165, 255),
                    0.9
                )

                update_status("STOPPED", "OFF")

            # -------------------------------------
            # 3. CALCULATE FPS
            # -------------------------------------

            current_time = time.time()

            elapsed_time = (
                current_time - previous_time
            )

            if elapsed_time > 0:

                fps = 1.0 / elapsed_time

            previous_time = current_time

            # -------------------------------------
            # 4. DISPLAY FPS
            # -------------------------------------

            draw_text(
                frame,
                f"FPS: {fps:.1f}",
                (20, 305),
                (255, 255, 255)
            )

            # -------------------------------------
            # 5. UPDATE STATISTICS
            # -------------------------------------

            with statistics_lock:

                statistics["fps"] = round(
                    fps, 1
                )

                statistics["running_time"] = int(
                    time.time() - start_time
                )

            # -------------------------------------
            # 6. SAVE CURRENT FRAME
            # -------------------------------------

            with frame_lock:

                current_frame = frame.copy()

        except Exception as error:

            print("Camera Worker Error:", error)

            update_camera_status(False)

            stop_alarm()

            update_status("ERROR", "OFF")

            time.sleep(0.2)

    print("Camera Worker Stopped")


# =====================================================
# VIDEO STREAM GENERATOR
# =====================================================

def generate_frames():

    while not stop_event.is_set():

        try:

            with frame_lock:

                frame = current_frame.copy()

            success, buffer = cv2.imencode(
                ".jpg",
                frame,
                [
                    cv2.IMWRITE_JPEG_QUALITY,
                    85
                ]
            )

            if success:

                frame_bytes = buffer.tobytes()

                yield (

                    b"--frame\r\n"

                    b"Content-Type: image/jpeg\r\n"

                    b"Content-Length: "

                    + str(len(frame_bytes)).encode()

                    + b"\r\n\r\n"

                    + frame_bytes

                    + b"\r\n"

                )

            time.sleep(0.03)

        except Exception as error:

            print("Video Stream Error:", error)

            time.sleep(0.1)


# =====================================================
# APPLICATION LIFESPAN
# =====================================================

@asynccontextmanager
async def lifespan(app: FastAPI):

    global worker_thread

    print("=" * 60)

    print(APP_NAME)

    print(f"Version: {VERSION}")

    print("Application Starting...")

    print("=" * 60)

    stop_event.clear()

    worker_thread = Thread(

        target=camera_worker,

        daemon=True,

        name="CameraWorker"

    )

    worker_thread.start()

    print("Camera Worker Initialized")

    yield

    # -----------------------------------------
    # SHUTDOWN
    # -----------------------------------------

    print("Application Shutting Down...")

    stop_event.set()

    if worker_thread and worker_thread.is_alive():

        worker_thread.join(timeout=5)

    stop_alarm()

    # Release camera

    try:

        camera.release()

        print("Camera Released")

    except Exception as error:

        print("Camera Shutdown Error:", error)

    # Release MediaPipe

    try:

        if hasattr(face_detector, "release"):

            face_detector.release()

        elif hasattr(face_detector, "face_mesh"):

            face_detector.face_mesh.close()

        print("Face Detector Released")

    except Exception as error:

        print("Face Detector Shutdown Error:", error)

    # Release OpenCV

    try:

        cv2.destroyAllWindows()

    except Exception as error:

        print("OpenCV Shutdown Error:", error)

    print("Resources Released Successfully")


# =====================================================
# FASTAPI APPLICATION
# =====================================================

app = FastAPI(

    title=APP_NAME,

    version=VERSION,

    description="Real-Time AI Sleep Alarm Detector",

    lifespan=lifespan

)


# =====================================================
# STATIC FILES
# =====================================================

app.mount(

    "/static",

    StaticFiles(directory=STATIC_DIR),

    name="static"

)


# =====================================================
# TEMPLATES
# =====================================================

templates = Jinja2Templates(

    directory=TEMPLATE_DIR

)


# =====================================================
# HOME PAGE
# =====================================================

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):

    return templates.TemplateResponse(

        request,

        "index.html",

        {
            "title": APP_NAME
        }

    )


# =====================================================
# VIDEO FEED
# =====================================================

@app.get("/video")
@app.get("/video_feed")
def video():

    return StreamingResponse(

        generate_frames(),

        media_type=(
            "multipart/x-mixed-replace; boundary=frame"
        ),

        headers={

            "Cache-Control": "no-cache, no-store, must-revalidate",

            "Pragma": "no-cache",

            "X-Accel-Buffering": "no"

        }

    )


# =====================================================
# STATISTICS API
# =====================================================

@app.get("/statistics")
def statistics_api():

    with statistics_lock:

        return JSONResponse(

            content=statistics.copy()

        )


# =====================================================
# HEALTH CHECK
# =====================================================

@app.get("/health")
def health():

    with statistics_lock:

        camera_status = statistics["camera"]

    with control_lock:

        is_running = detection_running

    return {

        "status": "Running",

        "application": APP_NAME,

        "version": VERSION,

        "camera": camera_status,

        "detection": (

            "Running"
            if is_running
            else "Stopped"

        )

    }


# =====================================================
# START DETECTION
# =====================================================

@app.post("/start")
def start_detection():

    global detection_running

    global previous_status

    with control_lock:

        detection_running = True

    previous_status = "AWAKE"

    update_status("AWAKE", "OFF")

    return {

        "success": True,

        "message": "Detection Started"

    }


# =====================================================
# STOP DETECTION
# =====================================================

@app.post("/stop")
def stop_detection():

    global detection_running

    global previous_status

    with control_lock:

        detection_running = False

    stop_alarm()

    previous_status = "STOPPED"

    update_status("STOPPED", "OFF")

    return {

        "success": True,

        "message": "Detection Stopped"

    }


# =====================================================
# RESET STATISTICS
# =====================================================

@app.post("/reset")
def reset_statistics():

    global previous_status

    global start_time

    global fps

    # Reset sleep detector

    sleep_detector.reset()

    # Stop alarm

    stop_alarm()

    previous_status = "AWAKE"

    start_time = time.time()

    fps = 0.0

    with statistics_lock:

        statistics.update({

            "status": "AWAKE",

            "ear": 0.0,

            "blink_count": 0,

            "sleep_events": 0,

            "alarm": "OFF",

            "running_time": 0,

            "fps": 0.0

        })

    return {

        "success": True,

        "message": "Statistics Reset Successfully"

    }


# =====================================================
# RUN APPLICATION
# =====================================================

if __name__ == "__main__":

    import uvicorn

    uvicorn.run(

        app,

        host="127.0.0.1",

        port=8001,

        reload=False

    )
