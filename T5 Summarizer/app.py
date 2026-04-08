import os
import torch
from flask import Flask, request, jsonify
from transformers import T5TokenizerFast, AutoModelForSeq2SeqLM  # ✅ thêm T5TokenizerFast
app = Flask(__name__)

# ===== MODEL CONFIG =====
MODEL_NAME = "VietAI/vit5-base-vietnews-summarization"
MODELS_DIR = os.path.join(os.path.dirname(__file__), "..", "models")
MODEL_PATH = os.path.join(MODELS_DIR, MODEL_NAME.replace("/", "--"))

DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

os.makedirs(MODELS_DIR, exist_ok=True)

# ===== LOAD MODEL =====
def load_or_download_model():
    if os.path.exists(MODEL_PATH):
        print(f"Loading model from local: {MODEL_PATH}")
        tokenizer = T5TokenizerFast.from_pretrained(MODEL_PATH, from_slow=False)  # ✅
        model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_PATH)
    else:
        print(f"Downloading model: {MODEL_NAME}")
        tokenizer = T5TokenizerFast.from_pretrained(MODEL_NAME, from_slow=False)  # ✅
        model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)

        print(f"Saving model to: {MODEL_PATH}")
        tokenizer.save_pretrained(MODEL_PATH)
        model.save_pretrained(MODEL_PATH)

    model.to(DEVICE)
    model.eval()
    return tokenizer, model

tokenizer, model = load_or_download_model()

# ===== ROUTES =====
@app.route('/', methods=['GET'])
def home():
    return jsonify({
        'status': 'ok',
        'model': MODEL_NAME,
        'device': DEVICE
    })

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'healthy'})

# ===== SUMMARIZE =====
@app.route('/summarize', methods=['POST'])
def summarize():
    try:
        data = request.get_json()

        if not data or 'text' not in data:
            return jsonify({'error': 'Missing "text"'}), 400

        text = data['text'].strip()
        if not text:
            return jsonify({'error': 'Empty text'}), 400

        max_len = data.get('max_length', 150)

        # 🔥 FORMAT CHUẨN THEO VIETAI
        input_text = "vietnews: " + text + " </s>"

        encoding = tokenizer(
            input_text,
            return_tensors="pt",
            max_length=512,
            truncation=True
        )

        input_ids = encoding["input_ids"].to(DEVICE)
        attention_mask = encoding["attention_mask"].to(DEVICE)

        outputs = model.generate(
            input_ids=input_ids,
            attention_mask=attention_mask,
            max_length=max_len,
            num_beams=4,
            early_stopping=True
        )

        summary = tokenizer.decode(
            outputs[0],
            skip_special_tokens=True,
            clean_up_tokenization_spaces=True
        )

        return jsonify({'summary': summary})

    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ===== RUN =====
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)