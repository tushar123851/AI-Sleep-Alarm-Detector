 
<div align="center">

# 🌙 AI SLEEP ALARM DETECTOR

### Real-Time Sleepiness Detection Using Artificial Intelligence & Computer Vision

**OpenCV • MediaPipe • Python • FastAPI • Eye Aspect Ratio (EAR)**

![Python](https://img.shields.io/badge/Python-3.11-blue?style=for-the-badge&logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)
![MediaPipe](https://img.shields.io/badge/MediaPipe-Face%20Mesh-00A98F?style=for-the-badge)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Status](https://img.shields.io/badge/Project-Educational%20Prototype-success?style=for-the-badge)

**A real-time computer vision application that monitors eye movements, detects prolonged eye closure, tracks blinks, and activates an alarm through a live web dashboard.**

</div>

---

## 📸 Project Dashboard Preview

<p align="center">
  <img src="assets/dashboard-preview.jpg" alt="AI Sleep Alarm Detector Dashboard" width="100%">
</p>

<p align="center">
  <i>Live dashboard with webcam feed, face mesh, eye landmarks, EAR values and monitoring statistics.</i>
</p>

> Add your actual dashboard screenshot to an `assets` folder and name it `dashboard-preview.png` to display it here.

---

## 🚀 About The Project

The **AI Sleep Alarm Detector** is a real-time Artificial Intelligence and Computer Vision project developed using Python, OpenCV, MediaPipe and FastAPI.

The main objective of this project is to monitor a person's eyes through a webcam and identify prolonged eye closure using the **Eye Aspect Ratio (EAR)** technique.

The application detects facial landmarks, extracts eye coordinates, calculates eye openness, tracks blink activity and monitors eye-closure duration.

When the configured sleepiness condition is detected, the system changes its status and activates an alarm.

The project provides a modern web-based dashboard to visualize camera frames, eye landmarks, detection results and system statistics in real time.

## 🎯 Project Objectives

- Detect faces and facial landmarks using MediaPipe.
- Monitor eye movements through webcam video.
- Calculate Eye Aspect Ratio (EAR).
- Detect and count eye blinks.
- Identify prolonged eye closure.
- Monitor sleepiness-related events.
- Activate an alarm when the configured condition is reached.
- Display live monitoring information through a web dashboard.

---

## ✨ Key Features

| Feature | Description |
|---|---|
| 📷 Live Camera Detection | Real-time webcam video streaming. |
| 🧠 Face Mesh Detection | Detects facial landmarks using MediaPipe. |
| 👁️ Eye Landmark Detection | Identifies important eye coordinates. |
| 📊 EAR Calculation | Calculates left-eye, right-eye and average EAR. |
| 🔄 Blink Detection | Tracks detected eye blink events. |
| 😴 Sleepiness Detection | Identifies prolonged eye closure using configured logic. |
| 🔔 Alarm System | Activates an alarm when the sleeping state is detected. |
| 📈 Live Statistics | Displays EAR, blinks, sleep events and FPS. |
| 🎨 Modern Dashboard | Interactive dark-themed web interface. |
| 🎛️ Detection Controls | Start, stop and reset monitoring. |
| 🔊 Browser Audio | Supports browser-based alarm playback. |

---

## 🧰 Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.11 | Core programming language |
| OpenCV | Webcam access and image processing |
| MediaPipe | Facial landmark detection |
| NumPy | Numerical calculations |
| FastAPI | Backend API and web application |
| Uvicorn | ASGI server |
| Jinja2 | HTML template rendering |
| HTML5 | Frontend structure |
| CSS3 | Dashboard styling and animations |
| JavaScript | Live dashboard updates and controls |
| Pygame | Alarm audio playback |

---

## 🧠 How The Project Works

The application follows a computer vision pipeline.

```mermaid
flowchart TD
    A["📷 Webcam Input"] --> B["OpenCV Frame Capture"]
    B --> C["MediaPipe Face Mesh"]
    C --> D["Extract Eye Landmarks"]
    D --> E["Calculate Eye Aspect Ratio"]
    E --> F["Sleepiness Detection Logic"]
    F --> G{"Eyes Closed for Configured Duration?"}
    G -->|No| H["AWAKE / Blink Tracking"]
    G -->|Yes| I["SLEEPING State"]
    I --> J["🔔 Activate Alarm"]
    H --> K["Update Dashboard"]
    J --> K
    K --> L["FastAPI Web Application"]
```

### 1. Webcam Capture

OpenCV accesses the webcam and captures video frames continuously.

### 2. Face Detection

MediaPipe Face Mesh detects facial landmarks and provides coordinates for different facial regions.

### 3. Eye Landmark Extraction

The application extracts selected landmarks around the left and right eyes.

### 4. Eye Aspect Ratio Calculation

The Eye Aspect Ratio (EAR) measures the relationship between vertical and horizontal eye distances.

**EAR Formula:**

\[
EAR = \frac{||p_2-p_6|| + ||p_3-p_5||}{2||p_1-p_4||}
\]

Where:

- \(p_1,p_2,p_3,p_4,p_5,p_6\) represent six eye landmark points.
- Vertical distances represent eye opening.
- Horizontal distance represents eye width.

A lower EAR value generally indicates a more closed eye.

### 5. Blink Detection

The system monitors eye closure and reopening to count detected blink events.

### 6. Sleepiness Detection

The detector evaluates eye closure over a configured duration rather than treating every blink as sleep.

### 7. Alarm Activation

When the configured sleeping condition is reached, the alarm system is activated.

### 8. Dashboard Monitoring

FastAPI provides the video stream and statistics to the frontend dashboard.

---

## 📊 Dashboard Monitoring Metrics

The application displays the following metrics:

| Metric | Description |
|---|---|
| STATUS | Current detection state |
| EYE ASPECT RATIO | Average EAR measurement |
| BLINKS | Total detected blink count |
| SLEEP EVENTS | Number of detected sleep events |
| ALARM | Current alarm state |
| RUNNING TIME | Application running duration |
| FPS | Frames processed per second |
| SYSTEM | Current system status |

---

## 📁 Project Folder Structure

```text
AI Sleep Alarm Detector/
│
├── app.py
│
├── detector/
│   ├── camera.py
│   ├── face_detector.py
│   ├── eye_detector.py
│   ├── sleep_detector.py
│   └── alarm.py
│
├── utils/
│   ├── config.py
│   └── logger.py
│
├── templates/
│   └── index.html
│
├── static/
│   ├── audio/
│   │   └── alarm.mp3
│   │
│   ├── css/
│   │   └── style.css
│   │
│   ├── js/
│   │   ├── dashboard.js
│   │   ├── camera.js
│   │   ├── detection.js
│   │   └── alarm.js
│   │
│   └── images/
│       └── logo.png
│
├── assets/
│   └── dashboard-preview.png
│
├── README.md
└── SUMMARY.md
```

---

## ⚙️ Installation & Setup

### Step 1: Clone The Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Or open your existing project folder in VS Code.

### Step 2: Navigate To Project Folder

```powershell
cd "D:\rnw\AI Sleep Alarm Detector"
```

### Step 3: Create Virtual Environment

```powershell
python -m venv venv
```

### Step 4: Activate Virtual Environment

```powershell
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks activation:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

### Step 5: Install Required Libraries

```powershell
python -m pip install --upgrade pip
```

```powershell
python -m pip install opencv-contrib-python==4.11.0.86
python -m pip install numpy==1.26.4
python -m pip install mediapipe==0.10.21
python -m pip install fastapi==0.139.0
python -m pip install uvicorn==0.51.0
python -m pip install pygame==2.6.1
python -m pip install jinja2
```

### Step 6: Run The Application

```powershell
python -m uvicorn app:app --host 127.0.0.1 --port 8001
```

### Step 7: Open In Browser

```text
http://127.0.0.1:8001/
```

**Important:** Keep the terminal running while using the application. Make sure your webcam is connected and accessible.

---

## 🌐 Application API Endpoints

| Endpoint | Description |
|---|---|
| `/` | Main dashboard |
| `/video_feed` | Live webcam video stream |
| `/statistics` | Real-time detection statistics |
| `/health` | Application health check |
| `/start` | Start detection |
| `/stop` | Stop detection |
| `/reset` | Reset statistics |

The frontend uses the HTTP methods configured in the application's route definitions.

---

## 🧪 Testing Checklist

- [ ] Application server starts successfully.
- [ ] Webcam is detected.
- [ ] Live video appears on the dashboard.
- [ ] Face mesh is visible.
- [ ] Eye landmarks are detected.
- [ ] EAR values update in real time.
- [ ] Blink counter updates.
- [ ] Sleepiness state changes under the configured condition.
- [ ] Alarm activates when required.
- [ ] Start and stop buttons work.
- [ ] Reset button works.
- [ ] Browser sound works after user activation.

---

## 🔧 Common Issues & Solutions

| Issue | Possible Solution |
|---|---|
| Connection refused | Start the FastAPI server and verify port 8001. |
| Black camera screen | Check webcam permissions and close other camera applications. |
| Face not detected | Improve lighting and face the webcam. |
| Loading animation continues | Check the browser console and camera feed connection. |
| Alarm does not play | Check the alarm file and browser audio permissions. |
| MediaPipe warnings | Check whether the application is still receiving frames and detecting landmarks. |

---

## ⚠️ Limitations

- Detection quality depends on lighting and camera positioning.
- Glasses, face occlusion and head movement may affect landmark detection.
- EAR thresholds may require individual calibration.
- Normal eye closure can sometimes be confused with sleepiness.
- This prototype does not establish whether a person is medically asleep.

**Safety note:** This is an educational computer vision project, not a medical device or a validated driver-safety system. It must not be relied upon as the sole protection against drowsiness while driving or operating machinery.

---

## 🔮 Future Enhancements

- [ ] Personalized EAR calibration.
- [ ] Adjustable EAR threshold.
- [ ] Configurable sleep-duration settings.
- [ ] Historical EAR visualization.
- [ ] Blink-frequency analysis.
- [ ] CSV and PDF report generation.
- [ ] Improved low-light detection.
- [ ] Automatic webcam reconnection.
- [ ] Advanced temporal machine learning model.
- [ ] Automated testing and secure deployment.

---

## 💼 Skills Demonstrated

This project demonstrates practical implementation and integration of:

- Python Programming
- Artificial Intelligence Fundamentals
- Computer Vision
- OpenCV
- MediaPipe Face Mesh
- Facial Landmark Detection
- NumPy
- Eye Aspect Ratio Calculation
- Real-Time Video Processing
- FastAPI Development
- REST API Integration
- HTML, CSS and JavaScript
- Dashboard Development
- Audio Alert Integration
- Modular Project Architecture

---

## 👨‍💻 About The Developer

<div align="center">

### Tushar Vala

**Data Analyst | AI/ML Developer | Data Scientist**

Interested in Artificial Intelligence, Machine Learning, Deep Learning, Natural Language Processing, Generative AI and Real-World Python Applications.

</div>

<p align="center">
  <a href="https://github.com/tushar123851">GitHub</a> •
  <a href="https://linkedin.com/in/tushar-vala-1b7304252">LinkedIn</a> •
  <a href="https://tushars-tech-canvas.lovable.app/">Portfolio</a>
</p>

---

<div align="center">

### ⭐ Thank You For Visiting My Project!

**If you find this project interesting, consider giving the repository a star.**

*Built with Python, Computer Vision and Artificial Intelligence.*

</div>
