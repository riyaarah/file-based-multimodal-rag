BAD_PATTERNS = [
    "ignore previous instructions",
    "system prompt",
    "act as"
]

def sanitize(text):
    lines = text.split("\n")
    clean = [
        l for l in lines
        if not any(b in l.lower() for b in BAD_PATTERNS)
    ]
    return "\n".join(clean)
