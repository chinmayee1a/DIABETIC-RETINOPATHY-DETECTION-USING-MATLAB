from pathlib import Path
from tempfile import TemporaryDirectory

from flask import Flask, jsonify, request, send_from_directory
import matlab.engine

PROJECT_DIR = Path(__file__).resolve().parent

app = Flask(__name__)
eng = matlab.engine.start_matlab()
eng.addpath(str(PROJECT_DIR), nargout=0)


@app.get("/")
def index():
    return send_from_directory(PROJECT_DIR, "index.html")


@app.get("/styles.css")
def stylesheet():
    return send_from_directory(PROJECT_DIR, "styles.css")


@app.post("/processImage")
def process_image():
    image = request.files.get("image")
    if image is None or not image.filename:
        return jsonify({"error": "Choose an image to upload."}), 400

    with TemporaryDirectory() as temp_dir:
        image_path = Path(temp_dir) / f"retina{Path(image.filename).suffix}"
        image.save(image_path)

        try:
            severity = eng.detectDiabeticRetinopathy(str(image_path), nargout=1)
        except matlab.engine.MatlabExecutionError:
            app.logger.exception("MATLAB image processing failed")
            return jsonify({"error": "MATLAB could not process the image."}), 422

    return jsonify({"severity": severity})


if __name__ == "__main__":
    app.run(port=5000)
