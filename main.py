
import io
import base64
from pathlib import Path

import cv2
import numpy as np
import tensorflow as tf

from PIL import Image
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles


# --------------------------------------------------
# FASTAPI APPLICATION
# --------------------------------------------------

app = FastAPI(
    title="Brain Tumor Detection API",
    description="CNN Classification and U-Net Segmentation",
    version="1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


# --------------------------------------------------
# PROJECT PATHS
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_DIR = BASE_DIR / "models"
FRONTEND_DIR = BASE_DIR / "frontend"


# --------------------------------------------------
# CNN CLASSIFIER
# --------------------------------------------------

def build_classifier():

    model = tf.keras.Sequential([
        tf.keras.layers.Input(shape=(224, 224, 1)),

        tf.keras.layers.Conv2D(
            32, 3, activation="relu", padding="same"
        ),
        tf.keras.layers.MaxPooling2D(2),

        tf.keras.layers.Conv2D(
            64, 3, activation="relu", padding="same"
        ),
        tf.keras.layers.MaxPooling2D(2),

        tf.keras.layers.Conv2D(
            128, 3, activation="relu", padding="same"
        ),
        tf.keras.layers.MaxPooling2D(2),

        tf.keras.layers.GlobalAveragePooling2D(),

        tf.keras.layers.Dense(128, activation="relu"),
        tf.keras.layers.Dropout(0.4),

        tf.keras.layers.Dense(3, activation="softmax")
    ])

    weights_path = (
        MODEL_DIR / "brain_tumor_cnn_exp3.weights.h5"
    )

    if not weights_path.exists():
        raise FileNotFoundError(
            f"CNN weights not found: {weights_path}"
        )

    model.load_weights(str(weights_path))

    print("CNN classifier loaded successfully!")

    return model


classifier = build_classifier()


# --------------------------------------------------
# U-NET SEGMENTATION MODEL
# --------------------------------------------------

unet_path = MODEL_DIR / "best_brain_tumor_unet.keras"

if not unet_path.exists():
    raise FileNotFoundError(
        f"U-Net model not found: {unet_path}"
    )

segmenter = tf.keras.models.load_model(
    str(unet_path),
    compile=False
)

print("U-Net model loaded successfully!")


# --------------------------------------------------
# HOME / HEALTH ENDPOINT
# --------------------------------------------------

@app.get("/health")
def health():

    return {
        "status": "healthy",
        "classifier": "Loaded",
        "segmenter": "Loaded"
    }


# --------------------------------------------------
# PREDICTION ENDPOINT
# --------------------------------------------------

@app.post("/predict")
async def predict(file: UploadFile = File(...)):

    if file.content_type not in [
        "image/jpeg",
        "image/png"
    ]:
        raise HTTPException(
            status_code=400,
            detail="Only JPG, JPEG and PNG images are supported."
        )

    try:

        contents = await file.read()

        if not contents:
            raise HTTPException(
                status_code=400,
                detail="Uploaded file is empty."
            )

        # Read MRI image
        image = Image.open(
            io.BytesIO(contents)
        ).convert("L")

        original = np.array(image)

        # Resize
        resized = cv2.resize(
            original,
            (224, 224)
        )

        resized = resized.astype(np.float32)

        # Normalize
        normalized = (
            (resized - resized.min()) /
            (resized.max() - resized.min() + 1e-8)
        )

        input_tensor = np.expand_dims(
            normalized,
            axis=(0, -1)
        )

        # ------------------------------------------
        # CNN CLASSIFICATION
        # ------------------------------------------

        prediction = classifier.predict(
            input_tensor,
            verbose=0
        )[0]

        class_names = [
            "Meningioma",
            "Glioma",
            "Pituitary"
        ]

        predicted_index = int(
            np.argmax(prediction)
        )

        predicted_class = class_names[predicted_index]

        confidence = float(
            prediction[predicted_index] * 100
        )

        # ------------------------------------------
        # U-NET SEGMENTATION
        # ------------------------------------------

        mask_prediction = segmenter.predict(
            input_tensor,
            verbose=0
        )[0]

        mask_probabilities = np.squeeze(
            mask_prediction
        )

        binary_mask = (
            mask_probabilities >= 0.3
        ).astype(np.uint8)

        # ------------------------------------------
        # CREATE SEGMENTATION OVERLAY
        # ------------------------------------------

        original_color = cv2.cvtColor(
            resized.astype(np.uint8),
            cv2.COLOR_GRAY2BGR
        )

        overlay_color = np.zeros_like(
            original_color
        )

        # Red indicates predicted tumor region
        overlay_color[binary_mask == 1] = [
            0, 0, 255
        ]

        overlay = cv2.addWeighted(
            original_color,
            0.7,
            overlay_color,
            0.3,
            0
        )

        # ------------------------------------------
        # ENCODE IMAGE
        # ------------------------------------------

        success, encoded_image = cv2.imencode(
            ".png",
            overlay
        )

        if not success:
            raise HTTPException(
                status_code=500,
                detail="Could not generate segmentation image."
            )

        image_base64 = base64.b64encode(
            encoded_image.tobytes()
        ).decode("utf-8")

        mask_pixels = int(
            np.sum(binary_mask)
        )

        return {
            "predicted_class": predicted_class,
            "confidence": round(confidence, 2),
            "segmentation_image": image_base64,
            "mask_pixels": mask_pixels,
            "segmentation_status": (
                "A region was predicted."
                if mask_pixels > 0
                else "No region was predicted by U-Net."
            ),
            "disclaimer": (
                "Educational project only. This is not "
                "a medical diagnosis. U-Net segmentation "
                "may fail on some MRI images."
            )
        }

    except HTTPException:
        raise

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=f"Prediction failed: {str(e)}"
        )


# --------------------------------------------------
# SERVE FRONTEND
# KEEP THIS SECTION AT THE VERY BOTTOM
# --------------------------------------------------

if not FRONTEND_DIR.exists():
    raise FileNotFoundError(
        f"Frontend folder not found: {FRONTEND_DIR}"
    )

app.mount(
    "/",
    StaticFiles(
        directory=str(FRONTEND_DIR),
        html=True
    ),
    name="frontend"
)
