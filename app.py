from flask import Flask, request, render_template
import os
from coral_predict import classify_image
from database import save_prediction  # Ensure this exists

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form.get("name")
        country = request.form.get("country")
        temperature = request.form.get("temperature")

        if "file" not in request.files:
            return "No file uploaded"

        file = request.files["file"]
        if file.filename == "":
            return "No selected file"

        # Save the uploaded file
        image_path = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(image_path)

        # Convert to relative path for HTML rendering
        image_url = "/" + image_path.replace("\\", "/")  

        # Get prediction
        prediction, confidence = classify_image(image_path)

        # Save to database
        save_prediction(image_path, prediction, confidence, name, country, temperature)

        return render_template("index.html", 
                               prediction=prediction, 
                               confidence=confidence, 
                               image_url=image_url)  # Pass image URL to HTML

    return render_template("index.html", image_url=None)

if __name__ == "__main__":
    app.run(debug=True)
