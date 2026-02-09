#KartikBhaba_Task1
import spacy
import json
import random
from spacy.training.example import Example

def main():
    with open("train_data.json", "r", encoding="utf-8") as f:
        TRAIN_DATA = json.load(f)

    nlp = spacy.load("en_core_web_sm")

    if "ner" not in nlp.pipe_names:
        ner = nlp.add_pipe("ner")
    else:
        ner = nlp.get_pipe("ner")

    for _, annotations in TRAIN_DATA:
        for ent in annotations["entities"]:
            ner.add_label(ent[2])

    optimizer = nlp.resume_training()

    for epoch in range(15):
        random.shuffle(TRAIN_DATA)
        losses = {}

        for text, annotations in TRAIN_DATA:
            doc = nlp.make_doc(text)
            example = Example.from_dict(doc, annotations)
            nlp.update([example], drop=0.3, losses=losses)

        print(f"Epoch {epoch+1}, Losses: {losses}")

    nlp.to_disk("model")
    print("Model saved to ./model")

if __name__ == "__main__":
    main()
