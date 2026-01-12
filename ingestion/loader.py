# ingestion/loader.py
import os
import docx2txt
import PyPDF2
from PIL import Image
import pytesseract

def load_file(path):
    """
    Load a single file and return a list of dicts with keys:
    - source: file path
    - text: extracted text content
    """
    ext = os.path.splitext(path)[1].lower()
    texts = []

    if ext in [".txt", ".md"]:
        with open(path, "r", encoding="utf-8") as f:
            texts.append({"source": path, "text": f.read()})

    elif ext == ".pdf":
        text = ""
        with open(path, "rb") as f:
            reader = PyPDF2.PdfReader(f)
            for page in reader.pages:
                text += page.extract_text() + "\n"
        texts.append({"source": path, "text": text})

    elif ext in [".docx"]:
        text = docx2txt.process(path)
        texts.append({"source": path, "text": text})

    elif ext in [".png", ".jpg", ".jpeg"]:
        # OCR for images
        img = Image.open(path)
        text = pytesseract.image_to_string(img)
        texts.append({"source": path, "text": text})

    else:
        print(f"Skipped unsupported file: {path}")

    return texts
