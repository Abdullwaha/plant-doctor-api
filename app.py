"""
DeepLeaf API - Plant Disease Classification Service
Author: Your Name
Version: 1.0.0
License: MIT

Production-grade Flask API for plant disease detection using PyTorch.
"""

import io
import json
import time
import os
import logging
from typing import Dict, Any, Tuple
import gdown
import torch
import torch.nn.functional as F
import torchvision.transforms as transforms
from PIL import Image
from flask import Flask, request, jsonify, Response
from werkzeug.exceptions import BadRequest, InternalServerError

# ========================================
# CONFIGURATION
# ========================================

MODEL_PATH = "classifier_scripted.pt"
CONFIG_PATH = "mobile_config.json"
GOOGLE_DRIVE_FILE_ID = "1IljFh0XUTGt4hiXyQBLQ9CLHg6E0Sijr"
PORT = int(os.environ.get("PORT", 10000))
MAX_IMAGE_SIZE = 10 * 1024 * 1024  # 10MB
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'webp'}

# ========================================
# LOGGING SETUP
# ========================================

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# ========================================
# MODEL INITIALIZATION
# ========================================

def download_model() -> None:
    """Download the model from Google Drive if not present."""
    if os.path.exists(MODEL_PATH):
        logger.info(f"Model already exists at {MODEL_PATH}")
        return
    
    try:
        logger.info("Downloading model from Google Drive...")
        url = f"https://drive.google.com/uc?id={GOOGLE_DRIVE_FILE_ID}"
        gdown.download(url, MODEL_PATH, quiet=False)
        logger.info("Model downloaded successfully")
    except Exception as e:
        logger.error(f"Failed to download model: {str(e)}")
        raise RuntimeError("Model download failed") from e


def load_model() -> torch.jit.ScriptModule:
    """Load the TorchScript model."""
    try:
        logger.info("Loading PyTorch model...")
        model = torch.jit.load(MODEL_PATH, map_location="cpu")
        model.eval()
        logger.info("Model loaded successfully")
        return model
    except Exception as e:
        logger.error(f"Failed to load model: {str(e)}")
        raise RuntimeError("Model loading failed") from e


def load_config() -> Dict[str, Any]:
    """Load configuration including class names."""
    try:
        logger.info("Loading configuration...")
        with open(CONFIG_PATH, 'r') as f:
            cfg = json.load(f)
        
        if "class_names" not in cfg:
            raise ValueError("Configuration missing 'class_names'")
        
        logger.info(f"Configuration loaded: {len(cfg['class_names'])} classes")
        return cfg
    except Exception as e:
        logger.error(f"Failed to load configuration: {str(e)}")
        raise RuntimeError("Configuration loading failed") from e


# Initialize model and config
download_model()
model = load_model()
config = load_config()
class_names = config["class_names"]

# ========================================
# IMAGE PREPROCESSING
# ========================================

transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )
])

# ========================================
# HELPER FUNCTIONS
# ========================================

def allowed_file(filename: str) -> bool:
    """Check if file extension is allowed."""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def validate_image(file) -> Tuple[bool, str]:
    """Validate uploaded image file."""
    if not file:
        return False, "No file provided"
    
    if file.filename == '':
        return False, "Empty filename"
    
    if not allowed_file(file.filename):
        return False, f"Invalid file type. Allowed: {', '.join(ALLOWED_EXTENSIONS)}"
    
    # Check file size
    file.seek(0, os.SEEK_END)
    size = file.tell()
    file.seek(0)
    
    if size > MAX_IMAGE_SIZE:
        return False, f"File too large. Maximum size: {MAX_IMAGE_SIZE / 1024 / 1024}MB"
    
    return True, "Valid"


def preprocess_image(file) -> torch.Tensor:
    """Load and preprocess image for model inference."""
    try:
        img = Image.open(file).convert("RGB")
        img_tensor = transform(img).unsqueeze(0)
        return img_tensor
    except Exception as e:
        logger.error(f"Image preprocessing failed: {str(e)}")
        raise ValueError("Invalid image format") from e


def format_class_name(raw_name: str) -> Dict[str, str]:
    """Format class name into readable components."""
    parts = raw_name.split('___')
    
    if len(parts) == 2:
        plant = parts[0].replace('_', ' ')
        disease = parts[1].replace('_', ' ')
        
        # Check if healthy
        is_healthy = disease.lower() == 'healthy'
        
        return {
            "plant": plant,
            "disease": disease,
            "status": "healthy" if is_healthy else "diseased",
            "raw": raw_name
        }
    
    return {
        "plant": "Unknown",
        "disease": raw_name.replace('_', ' '),
        "status": "unknown",
        "raw": raw_name
    }

# ========================================
# FLASK APPLICATION
# ========================================

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = MAX_IMAGE_SIZE

# ========================================
# ERROR HANDLERS
# ========================================

@app.errorhandler(BadRequest)
def handle_bad_request(e):
    """Handle 400 errors."""
    return jsonify({
        "error": "Bad Request",
        "message": str(e),
        "status": 400
    }), 400


@app.errorhandler(InternalServerError)
def handle_internal_error(e):
    """Handle 500 errors."""
    logger.error(f"Internal error: {str(e)}")
    return jsonify({
        "error": "Internal Server Error",
        "message": "An unexpected error occurred",
        "status": 500
    }), 500


@app.errorhandler(413)
def handle_file_too_large(e):
    """Handle file size limit exceeded."""
    return jsonify({
        "error": "File Too Large",
        "message": f"Maximum file size is {MAX_IMAGE_SIZE / 1024 / 1024}MB",
        "status": 413
    }), 413

# ========================================
# ROUTES
# ========================================

@app.route("/", methods=["GET"])
def home() -> Response:
    """Root endpoint - service information."""
    return jsonify({
        "service": "DeepLeaf API",
        "version": "1.0.0",
        "status": "online",
        "endpoints": {
            "GET /": "Service information",
            "GET /health": "Health check",
            "GET /info": "Model information",
            "POST /predict": "Image classification"
        },
        "documentation": "https://github.com/yourusername/deepleaf-api"
    })


@app.route("/health", methods=["GET"])
def health() -> Response:
    """Health check endpoint."""
    return jsonify({
        "status": "healthy",
        "model_loaded": model is not None,
        "classes_available": len(class_names),
        "timestamp": time.time()
    })


@app.route("/info", methods=["GET"])
def info() -> Response:
    """Model information endpoint."""
    return jsonify({
        "model": {
            "type": "TorchScript",
            "input_size": [224, 224],
            "classes": len(class_names),
            "framework": "PyTorch"
        },
        "supported_formats": list(ALLOWED_EXTENSIONS),
        "max_file_size_mb": MAX_IMAGE_SIZE / 1024 / 1024,
        "classes": class_names
    })


@app.route("/predict", methods=["POST"])
def predict() -> Response:
    """
    Main prediction endpoint.
    
    Accepts: multipart/form-data with 'image' field
    Returns: JSON with classification results
    """
    start_time = time.time()
    
    try:
        # Validate request
        if "image" not in request.files:
            logger.warning("Prediction request missing image field")
            return jsonify({
                "error": "No image provided",
                "message": "Please upload an image using the 'image' field"
            }), 400
        
        file = request.files["image"]
        
        # Validate image
        is_valid, message = validate_image(file)
        if not is_valid:
            logger.warning(f"Invalid image upload: {message}")
            return jsonify({
                "error": "Invalid image",
                "message": message
            }), 400
        
        # Preprocess image
        try:
            img_tensor = preprocess_image(file)
        except ValueError as e:
            return jsonify({
                "error": "Image processing failed",
                "message": str(e)
            }), 400
        
        # Perform inference
        with torch.no_grad():
            output = model(img_tensor)
            probabilities = F.softmax(output, dim=1)[0]
            confidence, class_idx = torch.max(probabilities, 0)
        
        # Get prediction details
        predicted_class = class_names[class_idx.item()]
        class_info = format_class_name(predicted_class)
        
        # Calculate processing time
        processing_time = (time.time() - start_time) * 1000
        
        # Prepare response
        response = {
            "success": True,
            "prediction": {
                "class": predicted_class,
                "plant": class_info["plant"],
                "disease": class_info["disease"],
                "status": class_info["status"],
                "confidence": round(confidence.item() * 100, 2)
            },
            "metadata": {
                "processing_time_ms": round(processing_time, 2),
                "model_version": "1.0.0",
                "timestamp": time.time()
            }
        }
        
        # Add top 3 predictions if confidence is not very high
        if confidence.item() < 0.95:
            top_k = torch.topk(probabilities, k=min(3, len(class_names)))
            response["prediction"]["alternatives"] = [
                {
                    "class": class_names[idx.item()],
                    "confidence": round(prob.item() * 100, 2)
                }
                for prob, idx in zip(top_k.values, top_k.indices)
            ][1:]  # Exclude the top prediction (already shown)
        
        logger.info(f"Prediction: {predicted_class} ({confidence.item()*100:.2f}%) in {processing_time:.2f}ms")
        
        return jsonify(response)
    
    except Exception as e:
        logger.error(f"Prediction error: {str(e)}", exc_info=True)
        return jsonify({
            "error": "Prediction failed",
            "message": "An unexpected error occurred during prediction"
        }), 500


# ========================================
# MAIN ENTRY POINT
# ========================================

if __name__ == "__main__":
    logger.info(f"Starting DeepLeaf API on port {PORT}")
    logger.info(f"Model: {MODEL_PATH}")
    logger.info(f"Classes: {len(class_names)}")
    
    app.run(
        host="0.0.0.0",
        port=PORT,
        debug=False,
        threaded=True
    )
