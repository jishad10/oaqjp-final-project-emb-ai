import re
from collections import Counter

# Simple keyword lexicon for each emotion
EMOTION_KEYWORDS = {
    'anger': ['angry', 'mad', 'furious', 'rage', 'annoyed', 'irritated', 'hate'],
    'disgust': ['disgust', 'gross', 'revolting', 'nasty', 'sick', 'yuck'],
    'fear': ['afraid', 'scared', 'fear', 'terrified', 'nervous', 'anxious', 'worried'],
    'joy': ['happy', 'joy', 'great', 'excited', 'glad', 'wonderful', 'love', 'delighted'],
    'sadness': ['sad', 'unhappy', 'depressed', 'down', 'blue', 'cry', 'sorrow', 'upset']
}

def emotion_detector(text_to_analyze):
    """
    Local stand-in for the Watson NLP Emotion Predict API.
    Returns the same dict shape: anger, disgust, fear, joy, sadness (+ dominant_emotion).
    """
    text = text_to_analyze.lower()
    words = re.findall(r"[a-z']+", text)
    word_count = Counter(words)

    scores = {}
    for emotion, keywords in EMOTION_KEYWORDS.items():
        hits = sum(word_count[kw] for kw in keywords)
        scores[emotion] = hits

    total = sum(scores.values())
    if total == 0:
        # neutral fallback so joy/fear/etc aren't all zero-division
        normalized = {k: 0.01 for k in scores}
    else:
        normalized = {k: round(v / total, 3) for k, v in scores.items()}

    normalized['dominant_emotion'] = max(normalized, key=normalized.get)
    return normalized