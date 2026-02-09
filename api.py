#KartikBhaba_Task1
import os
import uuid
import spacy
from fastapi import FastAPI, UploadFile, File
from ocr import extract_text
from predict import LABEL_MAP

app = FastAPI(title="Assignment1_KB_MlExtraction")
nlp = spacy.load("model")
UPLOAD_DIR = "temp_uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.get("/")
def home():
    return {"message": "Assignment1_KB_MLExtraction"}

@app.post("/predict")
async def predict_metadata(file: UploadFile = File(...)):

    ext = os.path.splitext(file.filename)[1]
    temp_name = f"{uuid.uuid4()}{ext}"
    temp_path = os.path.join(UPLOAD_DIR, temp_name)

    with open(temp_path, "wb") as f:
        f.write(await file.read())
    text = extract_text(temp_path)
    doc = nlp(text)
    extracted = {v: "" for v in LABEL_MAP.values()}
    for ent in doc.ents:
        if ent.label_ in LABEL_MAP:
            extracted[LABEL_MAP[ent.label_]] = ent.text

    os.remove(temp_path)
    return extracted
