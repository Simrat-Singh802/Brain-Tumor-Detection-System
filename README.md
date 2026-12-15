# Brain Tumor Detection System

An AI-powered brain tumor detection system that uses Deep Learning to classify brain MRI images and segment tumor regions.

## 📌 Project Overview

The **Brain Tumor Detection System** is a deep learning-based project designed to assist in the analysis of brain MRI images.

The system combines two deep learning approaches:

- **Convolutional Neural Network (CNN):** Classifies MRI images into three tumor categories.
- **U-Net:** Performs tumor segmentation to identify and highlight tumor regions in MRI images.

The project also includes a web application that allows users to upload MRI images and view the model's predictions.

## ✨ Key Features

- MRI image upload through a web interface.
- Brain tumor classification using CNN.
- Tumor segmentation using U-Net.
- Prediction confidence display.
- Visual representation of segmentation results.
- User-friendly web application.

## 🧠 Supported Tumor Classes

The CNN model supports three categories:

1. Glioma
2. Meningioma
3. Pituitary Tumor

## ⚙️ Technologies Used

- Python
- TensorFlow / Keras
- Convolutional Neural Networks (CNN)
- U-Net Architecture
- NumPy
- Pandas
- Matplotlib
- OpenCV
- FastAPI
- HTML / CSS

## 🏗️ System Architecture

The system follows this general workflow:

1. User uploads a brain MRI image.
2. The image is preprocessed.
3. The CNN model performs tumor classification.
4. The U-Net model generates a tumor segmentation mask.
5. The web application displays the classification and segmentation results.

## 📊 Model Performance

### CNN Classification Results

| Experiment | Accuracy |
|---|---:|
| Experiment 1 | 64.01% |
| Experiment 2 | 61.70% |
| Experiment 3 | **75.32%** |

Best reported CNN accuracy: **75.32%**

### U-Net Segmentation Results

| Metric | Result |
|---|---:|
| Mean Dice Score | 0.67 |
| Mean IoU | 0.5873 |
| Test Images | 504 |

## 🖥️ Application Screenshots

Screenshots of the web application and model predictions will be added here.

## 🚀 Installation and Setup

1. Clone the repository:

   ```bash
   git clone YOUR_GITHUB_REPOSITORY_URL
   ```

2. Navigate to the project directory:

   ```bash
   cd Brain-Tumor-Detection-System
   ```

3. Install the required dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the Flask application using the entry-point file in the project.

   ```bash
   python main.py
   ```

   The exact entry-point filename may need to be adjusted to match the repository.

## 📁 Project Structure

The repository contains the model files, application code, preprocessing scripts, and supporting resources. Refer to the uploaded project folders for their exact organization.

## ⚠️ Disclaimer

This project is developed for educational and experimental purposes. It is not clinically validated and should not be used as a substitute for professional medical diagnosis.

## 👨‍💻 Author

**Simrat Singh**

B.Tech – Computer Science and Engineering

Guru Nanak Dev Engineering College, Ludhiana

## ⭐ Acknowledgement

This project was developed as part of the practical work associated with industrial training at AstirMind, Ludhiana.
