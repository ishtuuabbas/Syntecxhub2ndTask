# Project 2: Sentiment Analysis Tool

Machine-learning tool that classifies text as **positive** or **negative**.

## Structure
```
project2_sentiment/
├── data/reviews.csv        # labeled dataset (text,label)
├── generate_dataset.py     # creates the sample dataset
├── utils.py                # text cleaning
├── train.py                # TF-IDF + model training + evaluation
├── predict.py              # command-line interface
├── requirements.txt
└── README.md
```

## Setup
```
pip install -r requirements.txt
```

## Run
```
python generate_dataset.py          # (optional) re-create sample data
python train.py --model lr          # Logistic Regression
python train.py --model nb          # Naive Bayes
python predict.py                   # interactive prediction
```

## Pipeline
1. Load CSV  2. Clean text (lowercase, remove links/symbols/stopwords)
3. TF-IDF features (unigrams + bigrams)  4. Train Naive Bayes / Logistic Regression
5. Evaluate Accuracy and F1-score  6. Save model and predict from the console

## Important note
The included dataset is small and synthetic, so scores will be very high (near 100%).
For a real project, download a real dataset (IMDB Reviews, Sentiment140, Amazon reviews)
and save it as `data/reviews.csv` with columns `text,label` (positive/negative).
Expect ~85-90% accuracy on real data - report that honestly in your write-up.
