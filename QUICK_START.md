# Quick Start Guide

## Setup & Installation
Lưu ý: Dùng và tạo .venv với Python 3.11
Tạo 1 folder trống tên "models"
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
