from optimum.onnxruntime import ORTModelForSequenceClassification
from transformers import AutoTokenizer

model_id = "cardiffnlp/twitter-roberta-base-sentiment-latest"

model = ORTModelForSequenceClassification.from_pretrained(
    model_id,
    export=True
)

tokenizer = AutoTokenizer.from_pretrained(model_id)

model.save_pretrained("../backend/model")
tokenizer.save_pretrained("../backend/model")
