# Sentiment Analysis Microservice

A production-ready sentiment analysis microservice powered by a **RoBERTa-based model**, optimized using **ONNX Runtime** for fast CPU inference.

---

## Features

- 3-class Sentiment Classification (Positive / Neutral / Negative)
- RoBERTa-based Transformer model
- ONNX Optimized (Fast CPU Inference)
- FastAPI Backend (REST API)
- Streamlit Frontend
- File Upload Support (.txt, .pdf, .docx)
- Interactive Swagger API Documentation

---

## Project Structure

```bash
sentiment-microservice/
│
├── README.md
│
├── backend/
│   ├── requirements.txt
│   └── app/
│       ├── main.py
│       ├── config.py
│       ├── routes.py
│       ├── sentiment_service.py
│       ├── file_service.py
│       └── schemas.py
│
├── model_converter/
│   ├── requirements.txt
│   └── export_onnx.py
│
└── frontend/
    ├── requirements.txt
    └── app.py
```

---

## Run Locally

Follow the steps below to run the project on your local machine.

---

## Clone Repository

```bash
git clone https://github.com/<your-username>/sentiment-analysis-app.git
cd sentiment-analysis-app
```

---

## Export Model to ONNX (First Time Only)

Convert the trained RoBERTa model to ONNX format.

```bash
cd model_converter
pip install -r requirements.txt
python export_onnx.py
```

This will generate the ONNX model inside the backend model directory.

---

## Start Backend (FastAPI)

```bash
cd ../backend
python -m venv venv
```

### Activate Virtual Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Mac/Linux

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Backend Server

```bash
uvicorn app.main:app --reload
```

### Backend URL

```bash
http://127.0.0.1:8000
```

### Swagger API Docs

```bash
http://127.0.0.1:8000/docs
```

---

## Start Frontend (Streamlit)

Open a new terminal window.

```bash
cd frontend
python -m venv venv
```

## Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

### Mac/Linux

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Streamlit App

```bash
streamlit run app.py
```

### Frontend URL

```bash
http://localhost:8501
```

---

## Example API Request

### Endpoint

```bash
POST /analyze
```

### Request Body

```json
{
  "text": "This product is amazing!"
}
```

### Response

```json
{
  "sentiment": "Positive",
  "confidence": 0.97
}
```

---

## Model Information

- Base Model: RoBERTa
- Optimization: ONNX Runtime
- Inference: CPU Optimized
- Classes: Positive / Neutral / Negative

---

## Requirements

- Python 3.9+
- pip
- 8GB RAM recommended for smooth execution

---

## Author

Ankita Waglekar
