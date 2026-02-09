#KartikBhaba_Task1
import pandas as pd
import os
from ocr import extract_text
from tqdm import tqdm

def find_file(data_folder, base_name):
    base_name = base_name.strip()

#ext_in folder
    possible_exts = [
        ".png",
        ".jpg",
        ".jpeg",
        ".docx",
        ".pdf.docx",
    ]
    for ext in possible_exts:
        p = os.path.join(data_folder, base_name + ext)
        if os.path.exists(p):
            return p

    #Fallback
    for fname in os.listdir(data_folder):
        if fname.startswith(base_name):
            return os.path.join(data_folder, fname)
    return None

def load_dataset(csv_path, data_folder):
    df = pd.read_csv(csv_path)
    texts = []
    for _, row in tqdm(df.iterrows(), total=len(df)):
        base = str(row["File Name"])
        file_path = find_file(data_folder, base)
        if file_path is None:
            print(f"[WARN] No file found for {base} in {data_folder}, skipping.")
            texts.append("")  # keep row alignment
            continue
        text = extract_text(file_path)
        texts.append(text)

    df["text"] = texts
    return df
