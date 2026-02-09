#KartikBhaba_Task1
import json
import pandas as pd
from preprocess import load_dataset

FIELDS = {
    "Aggrement Value": "AGREEMENT_VALUE",
    "Aggrement Start Date": "START_DATE",
    "Aggrement End Date": "END_DATE",
    "Renewal Notice (Days)": "RENEWAL_NOTICE",
    "Party One": "PARTY_ONE",
    "Party Two": "PARTY_TWO"
}

def find_span(text, value):
    if pd.isna(value):
        return None
    value = str(value).strip()
    idx = text.lower().find(value.lower())
    if idx == -1:
        return None
    return (idx, idx + len(value))

def main():
    df = load_dataset("data/train.csv", "data/train")
    training_data = []
    for _, row in df.iterrows():
        text = row["text"]
        entities = []

        for col, label in FIELDS.items():
            span = find_span(text, row[col])
            if span:
                entities.append((span[0], span[1], label))

        if len(entities) > 0:
            training_data.append((text, {"entities": entities}))

    with open("train_data.json", "w", encoding="utf-8") as f:
        json.dump(training_data, f, ensure_ascii=False, indent=2)

    print(f"Saved {len(training_data)} training samples to train_data.json")

if __name__ == "__main__":
    main()
