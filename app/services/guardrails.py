
RISKY_KEYWORDS = [
    "fraud",
    "legal",
    "lawyer",
    "police",
    "complaint",
    "dispute",
    "chargeback",
    "damaged",
    "broken",
    "threat",
    "scam",
    "unauthorized payment",
    "payment stolen",
    "wrong charge",
    "speak to human",
    "human support",
    "manager",
]


def is_risky_question(question: str) -> bool:
    question_lower = question.lower()

    return any(
        keyword in question_lower
        for keyword in RISKY_KEYWORDS
    )
