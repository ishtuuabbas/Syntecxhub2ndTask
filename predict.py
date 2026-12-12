"""Command-line interface: type a sentence, get Positive/Negative."""
import sys

import joblib

from utils import clean_text


def main():
    try:
        model = joblib.load("sentiment_model.joblib")
    except FileNotFoundError:
        sys.exit("Model not found. Run 'python train.py' first.")

    print("Sentiment Analyzer - type a review (or 'quit' to exit)")
    while True:
        try:
            text = input("\nText> ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if text.lower() in {"quit", "exit", "q"}:
            break
        if not text:
            continue
        clean = clean_text(text)
        label = model.predict([clean])[0]
        conf = model.predict_proba([clean])[0].max() * 100
        print(f"Sentiment: {label.upper()}  (confidence {conf:.1f}%)")


if __name__ == "__main__":
    main()
