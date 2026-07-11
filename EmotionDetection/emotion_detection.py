import re
from collections import Counter

EMOTION_KEYWORDS = {
    'anger': ['angry', 'mad', 'furious', 'rage', 'annoyed', 'irritated', 'hate'],
    'disgust': ['disgust', 'gross', 'revolting', 'nasty', 'sick', 'yuck'],
    'fear': ['afraid', 'scared', 'fear', 'terrified', 'nervous', 'anxious', 'worried'],
    'joy': ['happy', 'joy', 'great', 'excited', 'glad', 'wonderful', 'love', 'delighted'],
    'sadness': ['sad', 'unhappy', 'depressed', 'down', 'blue', 'cry', 'sorrow', 'upset']
}

def emotion_detector(text_to_analyze):
    # Handle blank input - simulate a 400 status code response
    if not text_to_analyze or not text_to_analyze.strip():
        return {
            'anger': None,
            'disgust': None,
            'fear': None,
            'joy': None,
            'sadness': None,
            'dominant_emotion': None
        }

    text = text_to_analyze.lower()
    words = re.findall(r"[a-z']+", text)

    scores = {}
    for emotion, keywords in EMOTION_KEYWORDS.items():
        hits = sum(1 for word in words for kw in keywords if kw in word)
        scores[emotion] = hits

    total = sum(scores.values())
    if total == 0:
        normalized = {k: 0.0 for k in scores}
    else:
        normalized = {k: round(v / total, 3) for k, v in scores.items()}

    normalized['dominant_emotion'] = max(normalized, key=normalized.get)
    return normalized