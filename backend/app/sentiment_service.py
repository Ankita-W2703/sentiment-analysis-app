import json
import hashlib
import redis
import torch
import numpy as np
from optimum.onnxruntime import ORTModelForSequenceClassification
from transformers import AutoTokenizer
from .config import MODEL_PATH, LABELS


# -----------------------------
# Connect to Redis
# -----------------------------
# redis_client = redis.Redis(
#     host="redis",  # service name from docker-compose
#     port=6379,
#     decode_responses=True
# )
# import os

# REDIS_HOST = os.getenv("REDIS_HOST", "localhost")

# redis_client = redis.Redis(
#     host=REDIS_HOST,
#     port=6379,
#     decode_responses=True
# )

# -----------------------------
# Load ONNX Model
# -----------------------------
model = ORTModelForSequenceClassification.from_pretrained(MODEL_PATH)
tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH)


# -----------------------------
# Helper: Create Cache Key
# -----------------------------
def generate_cache_key(text: str) -> str:
    # Use hash to avoid very long Redis keys
    normalized = text.strip().lower()
    return "sentiment:" + hashlib.sha256(normalized.encode()).hexdigest()


# -----------------------------
# Sentiment Analysis With Caching
# -----------------------------
def analyze_sentiment(text: str):

    # cache_key = generate_cache_key(text)

    # Check Cache
    # try:
    #     cached_result = redis_client.get(cache_key)
    # except Exception:
    #     cached_result = None

    # if cached_result:
    #     print("Returning result from Redis cache")
    #     return json.loads(cached_result)

    print("Running ONNX model inference")

    # Tokenize with chunking
    tokens = tokenizer(
        text,
        truncation=True,
        padding="max_length",
        max_length=512,
        return_overflowing_tokens=True,
        return_tensors="pt"
    )

    input_ids = tokens["input_ids"]
    attention_mask = tokens["attention_mask"]

    chunk_logits = []

    for i in range(input_ids.shape[0]):
        chunk_inputs = {
            "input_ids": input_ids[i].unsqueeze(0),
            "attention_mask": attention_mask[i].unsqueeze(0)
        }

        outputs = model(**chunk_inputs)
        chunk_logits.append(outputs.logits)

    stacked_logits = torch.stack(chunk_logits)
    avg_logits = torch.mean(stacked_logits, dim=0)

    probs = torch.nn.functional.softmax(avg_logits, dim=-1)
    scores = probs.detach().numpy()[0]

    sentiment_index = int(np.argmax(scores))

    result = {
        "sentiment": LABELS[sentiment_index],
        "confidence": float(np.max(scores)),
        "probabilities": {
            LABELS[i]: float(scores[i]) for i in range(len(LABELS))
        }
    }

    # Store in Redis (1 hour expiration)
    # redis_client.setex(
    #     cache_key,
    #     3600,
    #     json.dumps(result)
    # )

    return result