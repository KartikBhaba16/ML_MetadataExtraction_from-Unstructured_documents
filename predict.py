#KartikBhaba_Task1
import spacy
import pandas as pd
import os
from preprocess import load_dataset

LABEL_MAP = {
    "AGREEMENT_VALUE": "Aggrement Value",
    "START_DATE": "Aggrement Start Date",
    "END_DATE": "Aggrement End Date",
    "RENEWAL_NOTICE": "Renewal Notice (Days)",
    "PARTY_ONE": "Party One",
    "PARTY_TWO": "Party Two",
}

def main():
    nlp = spacy.load("model")
    df = load_dataset("data/test.csv", "data/test")
    results = []

    for _, row in df.iterrows():
        text = row["text"]
        doc = nlp(text)

        extracted = {v: "" for v in LABEL_MAP.values()}

        for ent in doc.ents:
            if ent.label_ in LABEL_MAP:
                extracted[LABEL_MAP[ent.label_]] = ent.text

        extracted["File Name"] = row["File Name"]
        results.append(extracted)

    out_df = pd.DataFrame(results)
    out_df.to_csv("predictions.csv", index=False)
    print("Saved predictions to predictions.csv")

if __name__ == "__main__":
    main()
