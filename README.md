# 🌿 DeepLeaf API

**Professional Plant Disease Classification Service**

A production-grade REST API for real-time plant disease detection using deep learning. Built with PyTorch and Flask, designed for deployment on Render.

---

## 📋 Table of Contents

- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Quick Start](#-quick-start)
- [API Documentation](#-api-documentation)
- [Deployment](#-deployment)
- [Project Structure](#-project-structure)
- [Development](#-development)
- [Testing](#-testing)
- [Contributing](#-contributing)
- [License](#-license)

---

## ✨ Features

- **38 Plant Disease Classes**: Covers major crops including tomato, potato, corn, apple, grape, and more
- **High Accuracy**: Trained on PlantVillage dataset with state-of-the-art architecture
- **Fast Inference**: Average response time <300ms
- **Production Ready**: Comprehensive error handling, logging, and validation
- **Auto Model Download**: Automatically fetches model from Google Drive on first startup
- **RESTful API**: Clean, well-documented endpoints
- **Image Validation**: File type, size, and format validation
- **Detailed Responses**: Includes plant type, disease name, confidence, and alternative predictions

---

## 🛠 Tech Stack

- **Framework**: Flask 3.0.0
- **Deep Learning**: PyTorch 2.1.0 + TorchVision
- **Server**: Gunicorn (production)
- **Image Processing**: Pillow
- **Deployment**: Render.com
- **Python**: 3.11+

---

## 🚀 Quick Start

### Prerequisites

- Python 3.11 or higher
- pip package manager
- Git

### Local Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/deepleaf-api.git
cd deepleaf-api

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the server
python app.py
```

The API will be available at `http://localhost:10000`

---

## 📚 API Documentation

### Base URL
```
https://your-service.onrender.com
```

### Endpoints

#### 1. Service Information
```http
GET /
```

**Response:**
```json
{
  "service": "DeepLeaf API",
  "version": "1.0.0",
  "status": "online",
  "endpoints": {
    "GET /": "Service information",
    "GET /health": "Health check",
    "GET /info": "Model information",
    "POST /predict": "Image classification"
  }
}
```

---

#### 2. Health Check
```http
GET /health
```

**Response:**
```json
{
  "status": "healthy",
  "model_loaded": true,
  "classes_available": 38,
  "timestamp": 1707654321.123
}
```

---

#### 3. Model Information
```http
GET /info
```

**Response:**
```json
{
  "model": {
    "type": "TorchScript",
    "input_size": [224, 224],
    "classes": 38,
    "framework": "PyTorch"
  },
  "supported_formats": ["png", "jpg", "jpeg", "webp"],
  "max_file_size_mb": 10,
  "classes": ["Apple___Apple_scab", "Apple___Black_rot", ...]
}
```

---

#### 4. Plant Disease Prediction
```http
POST /predict
```

**Request:**
- **Content-Type**: `multipart/form-data`
- **Body**: 
  - `image`: Image file (PNG, JPG, JPEG, WEBP)
  - Max size: 10MB

**Example (cURL):**
```bash
curl -X POST \
  -F "image=@leaf_sample.jpg" \
  https://your-service.onrender.com/predict
```

**Example (Python):**
```python
import requests

url = "https://your-service.onrender.com/predict"
files = {"image": open("leaf_sample.jpg", "rb")}
response = requests.post(url, files=files)
print(response.json())
```

**Example (JavaScript):**
```javascript
const formData = new FormData();
formData.append('image', imageFile);

fetch('https://your-service.onrender.com/predict', {
  method: 'POST',
  body: formData
})
.then(response => response.json())
.then(data => console.log(data));
```

**Success Response (200 OK):**
```json
{
  "success": true,
  "prediction": {
    "class": "Tomato___Late_blight",
    "plant": "Tomato",
    "disease": "Late blight",
    "status": "diseased",
    "confidence": 98.76,
    "alternatives": [
      {
        "class": "Tomato___Early_blight",
        "confidence": 1.12
      }
    ]
  },
  "metadata": {
    "processing_time_ms": 234.56,
    "model_version": "1.0.0",
    "timestamp": 1707654321.123
  }
}
```

**Error Responses:**

**400 Bad Request** (No image):
```json
{
  "error": "No image provided",
  "message": "Please upload an image using the 'image' field"
}
```

**400 Bad Request** (Invalid format):
```json
{
  "error": "Invalid image",
  "message": "Invalid file type. Allowed: png, jpg, jpeg, webp"
}
```

**413 Payload Too Large**:
```json
{
  "error": "File Too Large",
  "message": "Maximum file size is 10MB",
  "status": 413
}
```

**500 Internal Server Error**:
```json
{
  "error": "Prediction failed",
  "message": "An unexpected error occurred during prediction"
}
```

---

## 🌐 Deployment

### Deploy to Render

1. **Create GitHub Repository**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin https://github.com/yourusername/deepleaf-api.git
   git push -u origin main
   ```

2. **Connect to Render**
   - Go to [render.com](https://render.com)
   - Click **New** → **Web Service**
   - Connect your GitHub repository

3. **Configure Service**
   - **Name**: `deepleaf-api` (or your choice)
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: Automatically detected from `Procfile`
   - **Instance Type**: Free (or Starter for production)

4. **Environment Variables** (Optional)
   - `PORT`: Automatically set by Render
   - Add any custom variables if needed

5. **Deploy**
   - Click **Create Web Service**
   - Wait 3-5 minutes for initial deployment (model download)

### Post-Deployment

Your API will be live at:
```
https://deepleaf-api.onrender.com
```

Test it:
```bash
curl https://deepleaf-api.onrender.com/health
```

---

## 📁 Project Structure

```
deepleaf-api/
│
├── app.py                    # Main Flask application
├── mobile_config.json        # Model class names configuration
├── requirements.txt          # Python dependencies
├── Procfile                  # Deployment configuration
├── .gitignore               # Git ignore rules
├── README.md                # This file
│
├── tests/                   # Test files (optional)
│   ├── test_api.py
│   └── test_model.py
│
└── docs/                    # Additional documentation
    ├── API.md
    └── DEPLOYMENT.md
```

**Note**: `classifier_scripted.pt` (model file) is downloaded automatically and should not be committed to Git.

---

## 🔧 Development

### Running Locally

```bash
# Activate virtual environment
source venv/bin/activate

# Run with Flask development server
python app.py

# Or with Gunicorn (production-like)
gunicorn --bind 0.0.0.0:10000 --workers 2 --threads 4 app:app
```

### Code Quality

```bash
# Format code
black app.py

# Lint code
pylint app.py
flake8 app.py

# Type checking
mypy app.py
```

### Adding New Features

1. Create a feature branch
2. Make changes
3. Test thoroughly
4. Submit pull request

---

## 🧪 Testing

### Manual Testing

```bash
# Test health endpoint
curl http://localhost:10000/health

# Test prediction
curl -X POST -F "image=@test_images/tomato_leaf.jpg" \
  http://localhost:10000/predict
```

### Automated Tests (TODO)

```bash
pytest tests/
```

---

## 📊 Supported Plant Diseases

### Crops Covered
- 🍎 Apple (4 classes)
- 🫐 Blueberry (1 class)
- 🍒 Cherry (2 classes)
- 🌽 Corn/Maize (4 classes)
- 🍇 Grape (4 classes)
- 🍊 Orange (1 class)
- 🍑 Peach (2 classes)
- 🫑 Pepper/Bell (2 classes)
- 🥔 Potato (3 classes)
- 🫐 Raspberry (1 class)
- 🫘 Soybean (1 class)
- 🎃 Squash (1 class)
- 🍓 Strawberry (2 classes)
- 🍅 Tomato (10 classes)

**Total**: 38 disease/health classes

---

## 🔒 Security Considerations

- **File Size Limit**: 10MB maximum
- **File Type Validation**: Only image formats allowed
- **Input Sanitization**: All inputs validated
- **Error Handling**: Sensitive information not exposed
- **Rate Limiting**: TODO - Add rate limiting for production

---

## 🚧 Roadmap

- [ ] Add rate limiting
- [ ] Implement caching
- [ ] Add API authentication
- [ ] Support batch predictions
- [ ] Add disease treatment recommendations
- [ ] Create admin dashboard
- [ ] Implement model versioning
- [ ] Add metrics and monitoring

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 👥 Authors

- **Your Name** - *Initial work* - [YourGitHub](https://github.com/yourusername)

---

## 🙏 Acknowledgments

- PlantVillage Dataset
- PyTorch Team
- Flask Community
- Render.com

---

## 📧 Contact

For questions or support:
- Email: your.email@example.com
- GitHub Issues: [Create an issue](https://github.com/yourusername/deepleaf-api/issues)
- Twitter: [@yourhandle](https://twitter.com/yourhandle)

---

## 📈 Stats

![GitHub stars](https://img.shields.io/github/stars/yourusername/deepleaf-api?style=social)
![GitHub forks](https://img.shields.io/github/forks/yourusername/deepleaf-api?style=social)
![GitHub issues](https://img.shields.io/github/issues/yourusername/deepleaf-api)
![GitHub license](https://img.shields.io/github/license/yourusername/deepleaf-api)

---

**Made with ❤️ for farmers and agriculture**
