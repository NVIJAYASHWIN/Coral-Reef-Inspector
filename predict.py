import tensorflow as tf
from tensorflow.keras.preprocessing import image
import numpy as np
import os

# Load the trained model
model_path = os.path.join(os.getcwd(), "model", "coral_reef_health_classifier.h5")
if not os.path.exists(model_path):
    print("Error: Model file not found!")
    exit(1)

model = tf.keras.models.load_model(model_path)

def classify_image(img_path):
    """Preprocess the image and return classification result."""
    
    if not os.path.exists(img_path):
        print(f"Error: Image '{img_path}' not found!")
        return "Error", 0.0  # Ensure two values are returned

    # Load and preprocess the image
    img = image.load_img(img_path, target_size=(128, 128))  
    img_array = image.img_to_array(img)  
    img_array = np.expand_dims(img_array, axis=0)  
    img_array = img_array / 255.0  # Normalize

    # Predict
    prediction = model.predict(img_array)[0][0]  # Extract probability
    confidence = float(prediction)  # Ensure it's a float

    # Determine class
    predicted_class = "Healthy" if confidence > 0.5 else "Bleached"

    return predicted_class, confidence  # Ensure exactly two values are returned
