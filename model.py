from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch

MODEL_NAME = "distilbert-base-uncased-finetuned-sst-2-english"

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForSequenceClassification.from_pretrained(MODEL_NAME)
model.eval()

@torch.no_grad()
def classify_text(text: str):
    if not text or not text.strip():
        return {"error": "Empty text"}

    inputs = tokenizer(text, return_tensors="pt", truncation=True, max_length=512)
    outputs = model(**inputs)
    probs = torch.nn.functional.softmax(outputs.logits, dim=1)[0]
    label_idx = torch.argmax(probs).item()
    label = model.config.id2label[label_idx]
    score = probs[label_idx].item()

    bullying_prob = probs[0].item()

    return {
        "label": label,
        "score": round(score, 4),
        "bullying_probability": round(bullying_prob, 4)
    }

