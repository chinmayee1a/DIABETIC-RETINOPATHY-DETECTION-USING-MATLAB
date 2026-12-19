# Diabetic Retinopathy Grading Prototype

A local web prototype that accepts a retinal fundus image in Flask, analyzes it in MATLAB, and returns a rule-based severity grade as JSON. The project demonstrates browser file upload, Python-to-MATLAB integration, and a classical image-processing pipeline.

## Architecture

```mermaid
flowchart TD
    A[Browser upload] --> B[Flask endpoint]
    B --> C[MATLAB Engine for Python]
    C --> D[Contrast enhancement and morphological filtering]
    D --> E[Pixel-area features and threshold rules]
    E --> F[JSON severity response]
```

The MATLAB function converts the image to grayscale and enhances local contrast with adaptive histogram equalization. It applies morphological opening and adaptive thresholding to derive vessel and bright-region masks. Fixed thresholds on the two mask areas produce one of four labels. They are No Diabetic Retinopathy, Mild, Moderate, and Severe.

## Run locally

### Prerequisites

- MATLAB with **Image Processing Toolbox**
- Python supported by your MATLAB release
- The matching [MATLAB Engine API for Python](https://www.mathworks.com/help/matlab/matlab_external/install-the-matlab-engine-for-python.html)

Clone the repository and create a virtual environment.

```bash
git clone https://github.com/chinmayee1a/DIABETIC-RETINOPATHY-DETECTION-USING-MATLAB.git
cd DIABETIC-RETINOPATHY-DETECTION-USING-MATLAB
python -m venv .venv
```

Activate it using `source .venv/bin/activate` on macOS or Linux, or `.venv\Scripts\Activate.ps1` in Windows PowerShell. Then install Flask and follow the MathWorks instructions above to install the engine version that matches your MATLAB release.

```bash
python -m pip install -r requirements.txt
python server.py
```

With the server running, open [the local upload form](http://127.0.0.1:5000/) and choose an RGB image. The browser displays the JSON response after submission. You can also call the endpoint directly.

```bash
curl -F "image=@retina.png" http://127.0.0.1:5000/processImage
```

A successful response has this format.

```json
{"severity": "Moderate"}
```

## Repository files

| File | Role |
| --- | --- |
| [server.py](server.py) | Serves the upload page, invokes MATLAB, and returns JSON |
| [detectDiabeticRetinopathy.m](detectDiabeticRetinopathy.m) | Generates masks, measures pixel areas, and applies grading rules |
| [index.html](index.html) and [styles.css](styles.css) | Browser upload form and styling |
| [requirements.txt](requirements.txt) | Flask dependency |

## Evaluation status

This is an educational image-processing prototype. The repository currently has no labeled evaluation set or measured classification metrics. The thresholds use raw pixel counts, so changes in image resolution or framing can affect the grade. The labels are heuristic outputs, and the project is intended for local demonstration and experimentation.
