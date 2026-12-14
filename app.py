
import spaces
import gradio as gr
import tensorflow as tf
import numpy as np
import json
from huggingface_hub import hf_hub_download

# Load the trained model from Hugging Face
MODEL_REPO = "NabakkaMary/food-image-classification-model"

model_path = hf_hub_download(
    repo_id=MODEL_REPO,
    filename="food_classification_model.keras"
)

class_names_path = hf_hub_download(
    repo_id=MODEL_REPO,
    filename="class_names.json"
)

# Load the model and food category names
model = tf.keras.models.load_model(model_path)

with open(class_names_path, "r") as file:
    class_names = json.load(file)

IMG_SIZE = 64

# Prediction function
@spaces.GPU(duration=15)
def predict(image):
    if image is None:
        return {}

    image = image.convert("RGB")
    image = image.resize((IMG_SIZE, IMG_SIZE))

    image_array = np.array(image, dtype=np.float32) / 255.0
    image_array = np.expand_dims(image_array, axis=0)

    predictions = model.predict(image_array, verbose=0)[0]

    top_indices = np.argsort(predictions)[-3:][::-1]

    results = {
        class_names[i]: float(predictions[i])
        for i in top_indices
    }

    return results

# Create the Gradio application
demo = gr.Interface(
    fn=predict,
    inputs=gr.Image(type="pil", label="Upload a food image"),
    outputs=gr.Label(
        num_top_classes=3,
        label="Predicted Food Categories"
    ),
    title="Food Image Classification System",
    description="Upload a food photograph to identify its category using our trained MobileNetV2 model."
)

demo.launch()
