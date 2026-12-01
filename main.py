
from flask import Flask, jsonify
import cv2

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "project": "School Safety Computer Vision",
        "status": "Running",
        "opencv_version": cv2.__version__,
        "message": "School Safety System is ready"
    })

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy"
    })

if __name__ == "__main__":
    app.run(debug=T
            rue)
