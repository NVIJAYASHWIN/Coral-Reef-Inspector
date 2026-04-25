import tensorflow as tf
from tensorflow.keras.preprocessing import image
import numpy as np
import os

# Load the trained model
model_path = os.path.join(os.getcwd(), "model", "coral_reef_health_classifier.h5")
model = tf.keras.models.load_model(model_path)

def classify_image(img_path):
    """Preprocesses and classifies an image."""
    
    # Load and preprocess the image
    img = image.load_img(img_path, target_size=(128, 128))  
    img_array = image.img_to_array(img)  
    img_array = np.expand_dims(img_array, axis=0)  
    img_array = img_array / 255.0  

    # Predict the image class (single probability output)
    prediction = model.predict(img_array)[0][0]  

    # ✅ Convert prediction to float and round it
    confidence = round(float(prediction), 2)  # Ensure confidence is a float

    # Classify based on threshold
    predicted_class = "Healthy" if confidence > 0.5 else "Bleached"

    return predicted_class, confidence  # Confidence is now correctly a float
