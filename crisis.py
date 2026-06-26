from typing import List

CRISIS_KEYWORDS: List[str] = [
    "suicide",
    "kill myself",
    "end my life",
    "self harm",
    "self-harm",
    "harm myself",
    "want to die",
    "don't want to live",
    "take my life",
    "hopeless",
    "can't go on",
    "ending it all",
    "overdose",
    "hurt myself",
    "worthless",
    "no reason to live"
]

SAFETY_MESSAGE = (
    "I'm really sorry that you're going through this. "
    "It sounds like you may be in immediate emotional distress. "
    "Please reach out to a trusted friend, family member, mental health professional, "
    "or emergency services right away. If you feel that you might act on these thoughts, "
    "call your local emergency number or a crisis helpline immediately. "
    "You do not have to face this alone, and help is available."
)

def contains_crisis_keywords(text: str) -> bool:
    text_lower = text.lower()
    return any(keyword in text_lower for keyword in CRISIS_KEYWORDS)