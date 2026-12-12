"""Creates data/reviews.csv - a small labeled sample dataset (text,label).
For a stronger project, replace it with a real dataset (IMDB, Amazon reviews, Sentiment140)
that has the same two columns: text,label (positive / negative)."""
import csv
import os
import random

random.seed(42)
pos_open = ["I absolutely loved", "Really enjoyed", "Great experience with", "Highly recommend", "Very happy with",
            "Fantastic quality of", "Wonderful", "Impressed by", "Totally worth buying", "Best purchase ever:"]
neg_open = ["I really hated", "Very disappointed with", "Terrible experience with", "Do not buy", "Totally unhappy with",
            "Awful quality of", "Worst", "Frustrated by", "Complete waste of money:", "Regret buying"]
things = ["this movie", "the phone", "this restaurant", "the service", "this book", "the hotel", "this laptop",
          "the app", "the delivery", "this course", "the headphones", "this game"]
pos_end = ["It was amazing and works perfectly.", "The staff were friendly and helpful.", "Excellent value for money.",
           "I will definitely use it again.", "Everything was smooth and fast.", "Beautiful design and great performance.",
           "A joy to use every day.", "Exceeded all my expectations."]
neg_end = ["It was boring and broke after a day.", "The staff were rude and unhelpful.", "Terrible value for money.",
           "I will never use it again.", "Everything was slow and buggy.", "Ugly design and poor performance.",
           "A pain to use every day.", "Failed to meet even basic expectations."]

rows = []
for _ in range(250):
    rows.append((f"{random.choice(pos_open)} {random.choice(things)}. {random.choice(pos_end)}", "positive"))
    rows.append((f"{random.choice(neg_open)} {random.choice(things)}. {random.choice(neg_end)}", "negative"))
rows = list(dict.fromkeys(rows))
random.shuffle(rows)

os.makedirs("data", exist_ok=True)
with open("data/reviews.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["text", "label"])
    w.writerows(rows)
print(f"Saved {len(rows)} reviews to data/reviews.csv")
