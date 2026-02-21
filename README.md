# 🎥 Multi-Camera Face Recognition & Attendance System 
  - A production-oriented real-time face recognition and attendance monitoring system built using Python, OpenCV, and face_recognition.

  Designed to handle multiple IP cameras (RTSP streams) with performance optimization techniques such as frame skipping, threaded video capture, and lightweight tracking.

## 🚀 Project Overview

- This system captures live video streams from multiple surveillance cameras and performs:

- Real-time face detection

- Face recognition against pre-trained encodings

- Lightweight tracking to reduce computational load

- Automatic absence logging

- GUI-based face enrollment & training

- The system is optimized to run on CPU-only environments.

- 🧠 Engineering Decisions

### 1️⃣ Performance Optimization

* Instead of running face recognition on every frame: * 

- Detection runs every N frames

- Tracking runs between detection cycles

- Frame resizing reduces CPU load

- Each camera runs in a dedicated thread

- This reduces latency and increases FPS significantly.

##  2️⃣ Modular Architecture
RTSP Cameras
     ↓
Threaded Video Capture
     ↓
Frame Resize
     ↓
Face Detection (interval-based)
     ↓
Face Recognition
     ↓
Tracking Layer
     ↓
Attendance & Logging


### 📁 Project Structure

mokadetection/
│
├── gui.py                 # Tkinter-based enrollment interface
├── train_faces.py        # Face encoding generation module
├── recognize_faces.py     # Multi-camera recognition engine
├── encodings.pickle       # Stored facial embeddings
├── absence_log.txt        # Absence records
└── dataset/
    └── person_name/
        ├── image1.jpg
        ├── image2.jpg
        

## 🛠 Technologies Used

- Python 3.8+

- OpenCV

- face_recognition (dlib-based embeddings)

- NumPy

- Tkinter (Desktop GUI)

- Multi-threading

## 🎓 Face Enrollment Workflow

- Add user images to:

- dataset/person_name/

- Run:

- python gui.py

- Click "Start Training"

- The system generates encodings.pickle containing facial embeddings.

### 🎥 Live RTSP Camera Support

- Supports:

- IP Cameras

- NVR Systems

- USB Cameras

- Multi-camera setups

- Example:

* rtsp_url = "rtsp://username:password@IP:554/Streaming/Channels/101"
cap = cv2.VideoCapture(rtsp_url)*

- For multiple cameras, each stream runs in a separate thread.

## ⚡ Performance Strategy

- Frame skipping (configurable interval)

- Lightweight tracking between recognition cycles

- Sub-stream usage for surveillance cameras

- Buffer reduction to prevent delay

- Resolution scaling (recommended 640x480)

### 📊 Scalability

Number of Cameras	Recommended Setup
1-2	i5 / Ryzen 5
3-4	i7 / Ryzen 7
5+	GPU recommended

### 🔐 Attendance & Monitoring

If a registered individual is not detected for a predefined duration:

- ABSENCE_TIME = 60

- An entry is written to:

absence_log.txt

### 🔮 Future Improvements

- YOLO-based detection (GPU acceleration)

- DeepSORT tracking

- REST API integration

- Database-backed attendance records

- Web dashboard monitoring

- Cloud deployment

- Docker containerization

## 📌 Key Skills Demonstrated

- Real-time computer vision systems

- Multi-threaded architecture

- Performance optimization

- RTSP video processing

- Face embedding pipelines

- Desktop UI development

- System modularization

 Developed by:

Abdulmalik Alsheraeai
