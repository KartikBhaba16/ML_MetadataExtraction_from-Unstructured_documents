#KartikBhaba_Task1
import pandas as pd

FIELDS = [
    "Aggrement Value",
    "Aggrement Start Date",
    "Aggrement End Date",
    "Renewal Notice (Days)",
    "Party One",
    "Party Two",
]

def main():
    gt = pd.read_csv("data/test.csv")
    pred = pd.read_csv("predictions.csv")

    merged = gt.merge(pred, on="File Name", suffixes=("_gt", "_pred"))

    for field in FIELDS:
        true = 0
        false = 0

        for _, row in merged.iterrows():
            gt_val = str(row[field + "_gt"]).strip()
            pred_val = str(row[field + "_pred"]).strip()

            if gt_val == pred_val and gt_val != "":
                true += 1
            else:
                false += 1

        recall = true / (true + false) if (true + false) > 0 else 0
        print(f"{field} Recall: {recall:.4f}")

if __name__ == "__main__":
    main()
