"""Train a sentiment model: load -> clean -> TF-IDF -> Naive Bayes / Logistic Regression -> evaluate -> save."""
import argparse
import re

import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, f1_score
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

from utils import clean_text


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default="data/reviews.csv")
    ap.add_argument("--model", choices=["nb", "lr"], default="lr", help="nb = Naive Bayes, lr = Logistic Regression")
    args = ap.parse_args()

    df = pd.read_csv(args.data).dropna(subset=["text", "label"])
    df["clean"] = df["text"].apply(clean_text)
    print(f"Loaded {len(df)} rows. Class counts:\n{df['label'].value_counts()}\n")

    X_train, X_test, y_train, y_test = train_test_split(
        df["clean"], df["label"], test_size=0.2, random_state=42, stratify=df["label"])

    clf = MultinomialNB() if args.model == "nb" else LogisticRegression(max_iter=1000)
    pipe = Pipeline([("tfidf", TfidfVectorizer(ngram_range=(1, 2), min_df=1)), ("clf", clf)])
    pipe.fit(X_train, y_train)

    pred = pipe.predict(X_test)
    print(f"Model: {'Naive Bayes' if args.model == 'nb' else 'Logistic Regression'}")
    print(f"Accuracy : {accuracy_score(y_test, pred):.4f}")
    print(f"F1-score : {f1_score(y_test, pred, pos_label='positive'):.4f}\n")
    print(classification_report(y_test, pred))

    joblib.dump(pipe, "sentiment_model.joblib")
    print("Model saved to sentiment_model.joblib")


if __name__ == "__main__":
    main()
