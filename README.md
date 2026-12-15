# 🎯 AttendAI – AI Powered Face Recognition Attendance System

AttendAI is an AI-powered student attendance management system that uses Computer Vision and Face Recognition to identify registered students and manage attendance records automatically.

The project combines **YOLOv8, FaceNet, OpenCV, Python, Pandas, Excel, and Streamlit** to build a face-recognition attendance workflow with an interactive dashboard.

## 🚀 Project Overview

AttendAI is designed to simplify traditional attendance management. Students can register by providing their Student ID and Name and capturing face images through a webcam. The system generates facial embeddings using FaceNet and uses them during face recognition.

Recognized students can have their attendance recorded in an Excel file. The Streamlit dashboard provides attendance statistics, records, analytics, and CSV report downloads.

## ✨ Key Features

### 👨‍🎓 Student Registration
- Enter Student ID and Student Name.
- Capture 4 student photos using a webcam.
- Store student photos in individual folders.

### 🧠 Face Recognition
- Generate facial embeddings using FaceNet.
- Store generated embeddings in a pickle file.
- Compare facial embeddings using cosine distance.
- Identify registered students.
- Reject faces that do not match the configured recognition threshold.

### 📸 Face Detection
- YOLOv8 face detection model integration and testing.
- Detect faces from webcam frames.
- Extract face regions for recognition.

### ✅ Attendance Management
- Mark attendance for recognized students.
- Store Student ID, Student Name, Date, Time, Total Photos, and Status.
- Prevent duplicate attendance for the same student on the same day.
- Save attendance records in Excel.

### 📊 Streamlit Dashboard
- Overview dashboard with attendance statistics.
- Registered Students count.
- Present Today and Absent Today.
- Attendance Rate.
- Recent Attendance Records.
- Attendance Records search and date filtering.
- Daily attendance trends.
- Student-wise attendance analytics.
- Download attendance reports in CSV format.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| YOLOv8 | Face detection |
| FaceNet | Face recognition and embeddings |
| OpenCV | Webcam access and image processing |
| DeepFace | Face representation and recognition |
| NumPy | Numerical operations and embedding comparison |
| Pandas | Attendance data processing |
| Matplotlib | Image visualization |
| Excel | Attendance data storage |
| Pickle | Facial embedding storage |
| Streamlit | Interactive dashboard |

## 📂 Project Structure

```text
AttendAI/
│
├── app.py
│
├── Attendance.ipynb
│
├── attendance.xlsx
│
├── face_embeddings.pkl
│
├── yolov8n-face.pt
│
├── Student/
│   ├── StudentID_StudentName/
│   │   ├── photo_1.jpg
│   │   ├── photo_2.jpg
│   │   ├── photo_3.jpg
│   │   └── photo_4.jpg
│   │
│   └── ...
│
├── requirements.txt
│
└── README.md
```

*Note: The files and folders shown above represent the project workflow. Some are generated when the application is executed.*

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/akshar292/AttendAI.git
```

### 2. Navigate to the Project Folder

```bash
cd AttendAI
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

Install the required packages:

```bash
pip install numpy pandas matplotlib openpyxl
pip install opencv-contrib-python==4.10.0.84
pip install deepface tf-keras
pip install ultralytics streamlit
```

### 5. Configure the Project

Update the project directory paths in the notebook according to your local system.

Make sure the required YOLOv8 face model file is available at the configured model path.

### 6. Run the Notebook

Open `Attendance.ipynb` in Jupyter Notebook or JupyterLab and execute the cells in sequence.

### 7. Run the Streamlit Dashboard

```bash
streamlit run app.py
```

The dashboard will open in your browser.

## 🔄 Project Workflow

```text
Student Registration
        |
        v
Capture Student Face Images
        |
        v
Generate FaceNet Embeddings
        |
        v
Store Embeddings
        |
        v
Capture Webcam Frame
        |
        v
Face Detection / Face Recognition
        |
        v
Compare Facial Embeddings
        |
        v
Identify Registered Student
        |
        v
Check Duplicate Attendance
        |
        v
Save Attendance in Excel
        |
        v
View Attendance in Streamlit Dashboard
```

## 📊 Dashboard Sections

| Section | Description |
|---|---|
| Overview | Displays attendance summary and recent records |
| Attendance Records | Search, filter, and view attendance history |
| Analytics | Displays attendance trends and student-wise statistics |
| About Project | Shows project information, technologies, and features |

## 🔐 Data Storage

The project uses local storage:

- **Student/** – Stores captured student face images.
- **face_embeddings.pkl** – Stores generated facial embeddings.
- **attendance.xlsx** – Stores attendance records.

Do not upload real student face images, facial embeddings, or personal attendance records to a public repository. Use appropriate consent and access controls when handling biometric data.

## ⚠️ Important Notes

- Webcam registration and recognition currently use local OpenCV camera access.
- The notebook uses Windows-specific local paths that must be updated on other systems.
- YOLOv8 face detection and FaceNet recognition are demonstrated through the notebook workflow.
- The recognition threshold is an initial setting and should be validated with genuine and unknown face samples before real-world use.
- The Streamlit dashboard reads attendance data from the local Excel file.
- Face recognition does not currently include a complete liveness or anti-spoofing system.

## 🔮 Future Improvements

- Cloud-based attendance storage.
- Secure student authentication.
- Browser-based camera support.
- Improved face recognition accuracy.
- Liveness detection.
- Role-based admin and student access.
- Attendance export in PDF and Excel formats.

## 👨‍💻 Author

**Akshar Bhavsar**

Computer Engineering | AI & Machine Learning Enthusiast

GitHub: [@akshar292](https://github.com/akshar292)

---

⭐ If you find this project useful, consider giving the repository a star!
