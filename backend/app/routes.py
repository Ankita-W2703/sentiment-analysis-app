from fastapi import APIRouter, UploadFile, File
from .schemas import TextRequest, BatchRequest
from .sentiment_service import analyze_sentiment
from .file_service import extract_text

router = APIRouter()

@router.post("/analyze")
async def analyze_text(request: TextRequest):
    result = analyze_sentiment(request.text)
    return result

@router.post("/batch-analyze")
async def batch_analyze(request: BatchRequest):
    results = [analyze_sentiment(text) for text in request.texts]
    return {"results": results}

@router.post("/analyze-file")
async def analyze_file(file: UploadFile = File(...)):
    text = extract_text(file)
    print(f"Extracted text: {text[:500]}...")  # Debugging line
    result = analyze_sentiment(text)
    return result
