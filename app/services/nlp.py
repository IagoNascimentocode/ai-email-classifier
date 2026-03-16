import re
import nltk
from nltk.corpus import stopwords
from nltk.stem import RSLPStemmer


def download_nltk_resources() -> None:
    try:
        stopwords.words("portuguese")
    except LookupError:
        nltk.download("stopwords")
        nltk.download("rslp")


download_nltk_resources()

STOP_WORDS = set(stopwords.words("portuguese"))
STEMMER = RSLPStemmer()


def normalize_text(text: str) -> str:
    text = text.lower()
    text = re.sub(r"\s+", " ", text)
    text = re.sub(r"[^\w\sà-úÀ-Ú]", "", text)
    return text.strip()


def preprocess_text(text: str) -> dict[str, str | list[str]]:
    normalized = normalize_text(text)
    tokens = normalized.split()
    filtered_tokens = [token for token in tokens if token not in STOP_WORDS]
    stemmed_tokens = [STEMMER.stem(token) for token in filtered_tokens]

    return {
        "original": text,
        "normalized": normalized,
        "tokens": tokens,
        "filtered_tokens": filtered_tokens,
        "stemmed_tokens": stemmed_tokens,
        "processed_text": " ".join(stemmed_tokens),
    }