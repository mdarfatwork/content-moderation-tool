import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification, AutoModelForSeq2SeqLM
from textwrap import shorten

# ---------------------------
# Toxicity Model
# ---------------------------
model_name_toxic = "unitary/toxic-bert"
tokenizer_toxic = AutoTokenizer.from_pretrained(model_name_toxic)
model_toxic = AutoModelForSequenceClassification.from_pretrained(model_name_toxic)

LABELS = ["toxic", "severe_toxic", "obscene", "threat", "insult", "identity_hate"]

def detect_toxicity(text):
    inputs = tokenizer_toxic(text, return_tensors="pt", padding=True, truncation=True)
    with torch.no_grad():
        outputs = model_toxic(**inputs)
        logits = outputs.logits
        probs = torch.sigmoid(logits)[0]  # Sigmoid for multi-label
    results = {label: float(probs[i]) for i, label in enumerate(LABELS)}
    return results

# ---------------------------
# Summarization Model
# ---------------------------
model_name_summarizer = "t5-small"
tokenizer_summarizer = AutoTokenizer.from_pretrained(model_name_summarizer)
model_summarizer = AutoModelForSeq2SeqLM.from_pretrained(model_name_summarizer)

def summarize_text(text, max_length=100):
    input_text = "summarize: " + text.strip().replace("\n", " ")
    inputs = tokenizer_summarizer(input_text, return_tensors="pt", truncation=True)
    summary_ids = model_summarizer.generate(inputs.input_ids, max_length=max_length, min_length=30, length_penalty=2.0, num_beams=4, early_stopping=True)
    summary = tokenizer_summarizer.decode(summary_ids[0], skip_special_tokens=True)
    return summary

# ---------------------------
# Main
# ---------------------------
if __name__ == "__main__":
    text_input = input("Enter text to analyze:\n")

    print("\n--- Toxicity Analysis ---")
    toxicity_results = detect_toxicity(text_input)
    for label, score in toxicity_results.items():
        print(f"{label}: {score:.2f}")

    print("\n--- Text Summary ---")
    summary = summarize_text(text_input)
    print(summary)
