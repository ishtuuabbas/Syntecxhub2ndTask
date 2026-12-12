import re

STOPWORDS = {"a", "an", "the", "is", "am", "are", "was", "were", "it", "this", "that", "i", "me", "my",
             "of", "to", "and", "in", "on", "for", "with", "at", "by", "or"}
# Negation words are kept on purpose: "not good" must stay different from "good".


def clean_text(text):
    text = str(text).lower()
    text = re.sub(r"http\S+|@\w+|#\w+", " ", text)   # urls, mentions, hashtags
    text = re.sub(r"[^a-z\s']", " ", text)            # keep letters only
    words = [w for w in text.split() if w not in STOPWORDS]
    return " ".join(words)
