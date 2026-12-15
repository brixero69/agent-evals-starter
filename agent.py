"""A stand-in agent: routes a support message to a queue.

Replace `run` with a call to your real agent. The eval runner only needs
a function that takes text and returns a dict.
"""

RULES = [
    ("refund", ["refund", "money back", "charged twice"]),
    ("billing", ["invoice", "receipt", "payment"]),
    ("technical", ["error", "crash", "not working", "bug"]),
]


def run(text: str) -> dict:
    lower = text.lower()
    for queue, words in RULES:
        if any(w in lower for w in words):
            return {"queue": queue, "needs_human": queue == "refund"}
    return {"queue": "general", "needs_human": False}
