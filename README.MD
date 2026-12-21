# Face Detection Using Haar Cascade and OpenCV

## 📌 Project Overview

This project is a simple real-time face detection system developed using Python and OpenCV. It uses the Haar Cascade Classifier (`haarcascade_frontalface_default.xml`) to detect human faces from images or a live webcam feed.

The system identifies faces by analyzing facial features and highlights detected faces with rectangular bounding boxes.

## 🎯 Project Objectives

- Detect human faces using computer vision.
- Understand how Haar Cascade Classifiers work.
- Implement real-time face detection using a webcam.
- Learn basic image processing using OpenCV.
- Explore object detection using pre-trained XML classifiers.

## 🛠️ Technologies Used

- **Python**: Programming language.
- **OpenCV**: Image processing and computer vision library.
- **Haar Cascade XML**: Pre-trained face detection classifier.
- **NumPy**: Numerical operations and image processing support.

## 📂 Project Structure

```text
Face-Detection/
│
├── haarcascade_frontalface_default.xml
├── face_detection.py
├── requirements.txt
├── README.md
│
└── output/
    └── detected_face.jpg
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/Face-Detection.git
```

### 2. Navigate to the Project Folder

```bash
cd Face-Detection
```

### 3. Install Required Libraries

```bash
pip install -r requirements.txt
```

### 4. Download Haar Cascade XML File

Download the pre-trained Haar Cascade XML file from the official OpenCV repository:

https://github.com/opencv/opencv/tree/master/data/haarcascades

Place `haarcascade_frontalface_default.xml` inside your project folder.

## 🚀 How to Run

Run the following command:

```bash
python face_detection.py
```

The webcam will start automatically and detect faces in real time.

Press **Q** to close the webcam window.

## 🔍 Working Process

1. Initialize the webcam using OpenCV.
2. Load the Haar Cascade XML classifier.
3. Capture video frames from the webcam.
4. Convert each frame into grayscale.
5. Apply the Haar Cascade classifier to detect faces.
6. Draw rectangular bounding boxes around detected faces.
7. Display the output in real time.

## 📦 Requirements

Create a `requirements.txt` file:

```text
opencv-python
numpy
```

## 📸 Expected Output

The application detects human faces from the webcam and displays rectangular bounding boxes around each detected face.

## 💡 Key Features

- Real-time face detection.
- Webcam-based detection.
- Pre-trained Haar Cascade classifier.
- Fast and lightweight implementation.
- Beginner-friendly computer vision project.

## ⚠️ Limitations

- Detection accuracy may decrease in low-light conditions.
- Side-facing faces may not be detected properly.
- Performance can be affected by face angles and occlusion.
- Haar Cascade is less robust than modern deep learning-based face detectors.

## 🔮 Future Improvements

- Add face recognition functionality.
- Save detected face images automatically.
- Count the number of detected faces.
- Implement multiple face detection.
- Explore deep learning-based face detection models.

## 👨‍💻 Author

**Your Name**

Computer Vision Enthusiast

---

⭐ If you find this project useful, feel free to explore and improve it!