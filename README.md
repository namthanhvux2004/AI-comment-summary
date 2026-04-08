# Quick Start Guide

## Setup & Installation
Lưu ý: Dùng và tạo .venv với Python 3.11
### 1. Install Dependencies
```bash
cd "T5 Summarizer"
pip install -r requirements.txt
```

### 2. Run the API
```bash
python app.py
```

The API will start at: **http://localhost:5000**

---

## Testing the API

### Quick Test (GET)
```bash
curl http://localhost:5000/
```

### Summarize Text (POST)
```bash
curl -X POST http://localhost:5000/summarize \
  -H "Content-Type: application/json" \
  -d '{"text":"The quick brown fox jumps over the lazy dog. The dog was sleeping under the tree. The fox was very fast and clever."}'
```

### With Custom Parameters
```bash
curl -X POST http://localhost:5000/summarize \
  -H "Content-Type: application/json" \
  -d '{"text":"Your text here...","max_length":500,"min_length":20}'
```

---

## Directory Structure

```
Text-Summarization-with-Transformers/
├── T5 Summarizer/              # Flask API application
│   ├── app.py                  # Main API code
│   ├── requirements.txt         # Dependencies
│   └── .env.example            # Configuration example
├── models/                      # Cached models (auto-created)
├── README.md                    # Full documentation
└── QUICK_START.md              # This file
```

---

## First Run

**First time running the API:**
- The T5-base model will be downloaded (~400MB) from Hugging Face
- Progress will be shown in the terminal
- Model is cached in `../models/` directory
- Takes about 2-5 minutes on a typical connection

**Subsequent runs:**
- Model loads from cache instantly
- API is ready to use immediately

---

## API Response Examples

### Success Response
```json
{
  "summary": "The fox was very fast and clever..."
}
```

### Error Response
```json
{
  "error": "Text field cannot be empty"
}
```

---

## Troubleshooting

**Issue:** "No module named 'flask'"
- **Solution:** Run `pip install -r requirements.txt` in the T5 Summarizer directory

**Issue:** "CUDA out of memory"
- **Solution:** The model defaults to CPU. For GPU support, ensure PyTorch CUDA version is installed: `pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118`

**Issue:** First request is very slow
- **Solution:** This is normal - the model is being initialized. Subsequent requests are much faster.

---

## API Endpoints Reference

| Method | Endpoint | Purpose |
|--------|----------|---------|
| GET | `/` | API info & endpoint list |
| GET | `/health` | Health check |
| POST | `/summarize` | Summarize text |

See README.md for detailed endpoint documentation.
# Text Summarization API

A lightweight Flask REST API for text summarization powered by the T5 (Text-To-Text Transfer Transformer) model.

## Features

- **Pre-trained Model**: Uses the T5-base model from Hugging Face
- **Model Caching**: First download caches the model locally; subsequent API calls use the cached model
- **REST API**: Simple JSON-based endpoints for text summarization
- **Production Ready**: Includes health checks and error handling

## Installation

### Requirements
- Python 3.7+
- pip

### Setup

1. Navigate to the project directory:
```bash
cd "Text-Summarization-with-Transformers/T5 Summarizer"
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Running the API

```bash
python app.py
```

The API will start at `http://localhost:5000`

### API Endpoints

#### 1. Get API Info
```
GET /
```
Returns API information and available endpoints.

**Response:**
```json
{
  "status": "ok",
  "api": "Text Summarization API",
  "model": "t5-base",
  "endpoints": {
    "POST /summarize": "Summarize text",
    "GET /health": "Health check",
    "GET /": "API info"
  }
}
```

#### 2. Health Check
```
GET /health
```
Check if the API is running and the model is loaded.

**Response:**
```json
{
  "status": "healthy",
  "model": "t5-base"
}
```

#### 3. Summarize Text (Main Endpoint)
```
POST /summarize
```

**Request Headers:**
```
Content-Type: application/json
```

**Request Body:**
```json
{
  "text": "Your long text to summarize here...",
  "max_length": 1024,
  "min_length": 30
}
```

**Parameters:**
- `text` (required): The text to summarize
- `max_length` (optional): Maximum length of summary (default: 1024)
- `min_length` (optional): Minimum length of summary (default: 30)

**Response:**
```json
{
  "summary": "Summarized text here..."
}
```

### Example Usage with cURL

```bash
curl -X POST http://localhost:5000/summarize \
  -H "Content-Type: application/json" \
  -d '{"text":"Your text to summarize goes here. Add more content..."}'
```

### Example Usage with Python

```python
import requests

url = "http://localhost:5000/summarize"
data = {
    "text": "Your long text to summarize...",
    "max_length": 1024,
    "min_length": 30
}

response = requests.post(url, json=data)
print(response.json()['summary'])
```

## Model Caching

The first time you run the API:
1. The model is downloaded from Hugging Face (~400MB)
2. The model is cached in the `models/` directory
3. Subsequent API calls use the cached model (no re-download needed)

The `models/` directory is created automatically and contains the pre-trained model and tokenizer.

## Technologies

- **Flask**: Web framework for the API
- **Transformers**: Hugging Face library for the T5 model
- **PyTorch**: Deep learning framework
- **SentencePiece**: Tokenizer used by T5

## Project Structure

```
Text-Summarization-with-Transformers/
├── T5 Summarizer/
│   ├── app.py              # Main Flask application
│   ├── requirements.txt     # Python dependencies
│   └── ...
├── models/                 # Cached models (auto-created)
├── README.md               # This file
└── ...
```

## Error Handling

The API includes proper error handling:

- **400 Bad Request**: Missing or invalid request parameters
- **500 Internal Server Error**: Server-side errors during summarization

## Performance Notes

- T5-base is a relatively lightweight model that works well on CPU
- For better performance, GPU is recommended (CUDA support)
- The first request will be slower due to model initialization
- Subsequent requests will be faster as the model is cached

## License

This project uses pre-trained models from Hugging Face.

  - T5 (`t5-base`)

