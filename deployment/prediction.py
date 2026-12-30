from pathlib import Path

import numpy as np
import streamlit as st
import tensorflow as tf
from tensorflow.keras.preprocessing import image

IMG_SIZE = 150
MODEL_PATH = Path(__file__).parent / "sequential_model.keras"

# Same order as the class indices used in training (alphabetical folder names)
CLASS_NAMES = ["Apple Scab", "Black Rot", "Cedar Apple Rust", "Healthy"]


def preprocess(file):
    """Prepare one image exactly as in training: RGB, 150 x 150, values from 0 to 1."""
    img = image.load_img(file, color_mode="rgb", target_size=(IMG_SIZE, IMG_SIZE))
    return np.expand_dims(image.img_to_array(img) / 255.0, axis=0)


@st.cache_resource
def load_model():
    return tf.keras.models.load_model(MODEL_PATH)


def show_prediction():
    st.title("Apple Leaf Disease Prediction")

    if not MODEL_PATH.exists():
        st.error(f"Model file not found. Put {MODEL_PATH.name} in the deployment folder.")
        return

    uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])
    if uploaded_file is None:
        return

    st.image(uploaded_file, caption="Uploaded image")
    probabilities = load_model().predict(preprocess(uploaded_file), verbose=0)[0]
    best = int(np.argmax(probabilities))
    st.write(f"Prediction: **{CLASS_NAMES[best]}** ({probabilities[best]:.0%} model score)")
    st.caption("The model always picks one of four classes, even if the photo is not an apple leaf.")
