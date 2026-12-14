

import streamlit as st
import tensorflow as tf
import numpy as np
import json
from PIL import Image
from huggingface_hub import hf_hub_download

# Page settings
st.set_page_config(
    page_title="Food Image Classifier",
    page_icon="🍽️",
    layout="centered"
)

st.title("🍽️ Food Image Classification System")
st.write(
    "Upload a food image and our trained MobileNetV2 "
    "model will predict its food category."
)

MODEL_REPO = "NabakkaMary/food-image-classification-model"
IMG_SIZE = 64

# Load the trained model
@st.cache_resource
def load_model():
    model_path = hf_hub_download(
        repo_id=MODEL_REPO,
        filename="food_classification_model.keras"
    )

    labels_path = hf_hub_download(
        repo_id=MODEL_REPO,
        filename="class_names.json"
    )

    model = tf.keras.models.load_model(model_path)

    with open(labels_path, "r") as file:
        class_names = json.load(file)

    return model, class_names


# Load model and labels
try:
    with st.spinner("Loading the food classification model..."):
        model, class_names = load_model()
    st.success("Model loaded successfully!")
except Exception as error:
    st.error("The model could not be loaded.")
    st.exception(error)
    st.stop()


# Upload an image
uploaded_file = st.file_uploader(
    "Choose a food image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    try:
        image = Image.open(uploaded_file).convert("RGB")

        st.image(
            image,
            caption="Uploaded food image",
            use_container_width=True
        )

        if st.button("Predict Food Category"):

            with st.spinner("Analyzing your image..."):

                resized_image = image.resize((IMG_SIZE, IMG_SIZE))

                image_array = np.array(
                    resized_image,
                    dtype=np.float32
                ) / 255.0

                image_array = np.expand_dims(image_array, axis=0)

                predictions = model.predict(
                    image_array,
                    verbose=0
                )[0]

                top_indices = np.argsort(predictions)[-3:][::-1]

                st.subheader("Prediction Results")

                for index in top_indices:
                    if isinstance(class_names, list):
                        label = class_names[int(index)]
                    else:
                        label = class_names.get(
                            str(int(index)),
                            class_names.get(int(index), str(index))
                        )

                    confidence = float(predictions[index]) * 100

                    st.write(f"**{label}**")
                    st.progress(
                        min(max(float(predictions[index]), 0.0), 1.0)
                    )
                    st.write(f"Confidence: {confidence:.2f}%")

    except Exception as error:
        st.error("We could not process this image. Please upload another image.")
        st.exception(error)

else:
    st.info("Please upload a JPG, JPEG or PNG food image to begin.")
