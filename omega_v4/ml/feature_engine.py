import re
import math

# ---------------------------
# 🧠 TITLE FEATURE ENGINEERING
# ---------------------------
def extract_title_features(title):

    title = title.lower()

    words = title.split()

    length = len(title)

    word_count = len(words)

    # hook detection
    hook_words = [
        "why", "secret", "truth", "shocking",
        "nobody", "stop", "mistake", "exposed"
    ]

    hook_score = sum(1 for w in words if w in hook_words)

    # urgency signals
    urgency_patterns = ["now", "today", "must", "never", "before"]

    urgency_score = sum(1 for w in words if w in urgency_patterns)

    # question format boost
    question = 1 if "?" in title or title.startswith("why") else 0

    return [
        length / 100,
        word_count / 20,
        hook_score / 5,
        urgency_score / 5,
        question
    ]


# ---------------------------
# 🧠 TREND FEATURE ENGINEERING
# ---------------------------
def extract_trend_features(trend_score, topic=""):

    topic = topic.lower()

    hot_topics = ["ai", "money", "trending", "crime", "relationship", "celeb"]

    topic_boost = sum(1 for t in hot_topics if t in topic)

    return [
        trend_score,
        topic_boost / 5
    ]


# ---------------------------
# 🧠 THUMBNAIL PROXY FEATURES
# (since you may not have real images yet)
# ---------------------------
def extract_thumbnail_features(title):

    # simulate visual intensity
    caps = sum(1 for c in title if c.isupper())

    emotion_words = ["amazing", "insane", "crazy", "wild", "unbelievable"]

    emo_score = sum(1 for w in title.lower().split() if w in emotion_words)

    return [
        caps / 10,
        emo_score / 5
    ]


# ---------------------------
# 🧠 MASTER FEATURE VECTOR
# ---------------------------
def build_features(title, trend_score=0.5, topic="general"):

    f1 = extract_title_features(title)
    f2 = extract_trend_features(trend_score, topic)
    f3 = extract_thumbnail_features(title)

    return f1 + f2 + f3
