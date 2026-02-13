import docx
from PyPDF2 import PdfReader
import re

def clean_text(text):
    text = text.replace("\x00", "")
    text = re.sub(r"\s+", " ", text)
    text = text.strip()
    return text

def extract_text(file):
    filename = file.filename.lower()

    if filename.endswith(".txt"):
        text = file.file.read().decode("utf-8")

    elif filename.endswith(".docx"):
        doc = docx.Document(file.file)
        text = "\n".join([p.text for p in doc.paragraphs])

    elif filename.endswith(".pdf"):
        reader = PdfReader(file.file)
        text = ""
        for page in reader.pages:
            extracted = page.extract_text()
            if extracted:
                text += extracted

    else:
        raise ValueError("Unsupported file format")

    return clean_text(text)
