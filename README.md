# KartikBhaba_Task1
README_KARTIKBHABA_TASK1
__________________________________________________________________________________________________________________________

* Extract key metadata from rental agreements (DOCX + scanned images) using ML.

| Virtual Environment Setup |
- Create virtual environment - python -m venv venv
Activate environment
* Mac/Linux - source venv/bin/activate
* Windows - venv\Scripts\activate
Install Dependencies
* pip install -r requirements.txt
Run the Program, From project root - python main.py

| REST API Usage |
- Start server:
uvicorn api:app --reload
Endpoint:
POST /predict
Response:
* JSON with extracted metadata

Fields:
- Agreement Value
- Agreement Start Date
- Agreement End Date
- Renewal Notice (Days)
- Party One
- Party Two

-> Project Code Base Structure
assignment1_solc/
├── data/
│   ├── train.csv
│   ├── test.csv
│   ├── train/
│   └── test/
├── ocr.py
├── preprocess.py
├── prep_train_dat.py
├── train_n.py
├── predict.py
├── evaluate.py
└── README.md

1. Dependencies set: pip install
spaCy - NLP framework for NER model training and inference
pandas - CSV loading, data manipulation
python-docx - Extract text from .docx files
pytesseract - OCR for scanned images
Pillow - Image handling for OCR
tqdm - Progress bars for dataset processing
scikit-learn - Utility support (metrics, future extensions)
Tesseract OCR (system dependency) is required for pytesseract.
* python -m spacy download en_core_web_sm
2. Prepare training data:
python prepare_training_data.py
3. Train model:
python train_ner.py
4. Predict on test set:
python predict.py
5. Evaluate:
python evaluate.py

Output
- predictions.csv
- Per-field Recall printed in console

~ Author: Kartik Bhaba