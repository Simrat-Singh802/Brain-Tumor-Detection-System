# 🧠 Brain Tumor Detection System

A deep learning-based application for brain tumor classification and tumor region segmentation using MRI images.

## 📌 Project Overview

The **Brain Tumor Detection System** uses deep learning techniques to analyse brain MRI images through two models:

- **Convolutional Neural Network (CNN):** Classifies MRI images into three brain tumor categories.
- **U-Net:** Generates segmentation masks to identify and highlight predicted tumor regions.

The project includes a web application where users can upload MRI images and view classification and segmentation results.

## ✨ Key Features

- Upload brain MRI images through a web interface.
- Brain tumor classification using CNN.
- Classification into three tumor categories.
- Display prediction confidence.
- Tumor region segmentation using U-Net.
- Visual representation of predicted tumor regions using a red overlay.

## 🧠 Supported Tumor Classes

The CNN model supports three categories:

1. Meningioma
2. Glioma
3. Pituitary Tumor

## ⚙️ Technologies Used

**Programming Language**
- Python

**Deep Learning**
- TensorFlow
- Keras
- Convolutional Neural Network (CNN)
- U-Net Architecture

**Image Processing and Numerical Computing**
- NumPy
- OpenCV
- Pillow

**Backend**
- FastAPI
- Uvicorn

**Frontend**
- HTML
- CSS
- JavaScript

## 💻 System Requirements

### Hardware Requirements

| Component | Minimum | Recommended |
|---|---|---|
| Processor | Intel Core i5 or equivalent | Intel Core i5/i7 or equivalent |
| RAM | 8 GB | 16 GB |
| Storage | 5 GB free space | 10 GB free space |
| GPU | Not required for basic inference | Compatible NVIDIA GPU |

### Software Requirements

- Windows 10/11 or Linux
- Python version compatible with TensorFlow
- Visual Studio Code or another Python IDE
- Google Chrome, Firefox or Microsoft Edge

## 🏗️ System Workflow

1. The user uploads a brain MRI image.
2. The image is converted to grayscale.
3. The image is resized to 224 × 224 pixels and normalized.
4. The CNN model predicts the tumor category.
5. The U-Net model generates a segmentation mask.
6. The predicted tumor region is highlighted using a red overlay.
7. The application displays the classification and segmentation results.

## 📊 Model Performance

### CNN Classification Results

| Experiment | Accuracy |
|---|---:|
| Experiment 1 | 64.01% |
| Experiment 2 | 61.70% |
| Experiment 3 | **75.32%** |

**Best reported CNN accuracy: 75.32%**

### U-Net Segmentation Results

| Evaluation Metric | Result |
|---|---:|
| Mean Dice Score | 0.67 |
| Mean IoU | 0.5873 |
| Test Images | 504 |

These values represent the experimental results reported for the project.

## 📁 Project Structure

```text
Brain-Tumor-Detection-System/
│
├── frontend/
│   ├── index.html
│   ├── script.js
│   ├── style.css
│   └── style-updates.css
│
├── models/
│   ├── best_brain_tumor_unet.keras
│   ├── brain_tumor_cnn_exp3.weights.h5
│   └── brain_tumor_cnn_exp3_final.keras
│
├── main.py
├── requirements.txt
└── README.md
```

## 🚀 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Simrat-Singh802/Brain-Tumor-Detection-System.git
```

### 2. Navigate to the Project Directory

```bash
cd Brain-Tumor-Detection-System
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Application

```bash
uvicorn main:app --host 127.0.0.1 --port 8001 --reload
```

### 6. Open the Application

Open your browser and visit:

**Web Application:**

```text
http://127.0.0.1:8001
```

**FastAPI Interactive Documentation:**

```text
http://127.0.0.1:8001/docs
```

## ⚠️ Disclaimer

This project is developed for educational and experimental purposes. It is not clinically validated and must not be used as a substitute for professional medical diagnosis or treatment.

## 👨‍💻 Author

**Simrat Singh**

B.Tech – Computer Science and Engineering

Guru Nanak Dev Engineering College, Ludhiana

## ⭐ Acknowledgement

This project was developed as part of the practical work associated with industrial training at AstirMind, Ludhiana.
