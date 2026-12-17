def shorten(text: str, limit: int) -> str:
    """Cut text to at most `limit` characters, ending with an ellipsis when cut."""
    if limit < 1:
        raise ValueError("limit must be at least 1")
    if len(text) <= limit:
        return text
    return text[: limit - 1].rstrip() + "…"


def is_valid_isbn10(code: str) -> bool:
    """Check if a string is a valid ISBN-10, ignoring spaces and hyphens."""
    cleaned = code.replace(" ", "").replace("-", "")
    if len(cleaned) != 10:
        return False
    total = 0
    for i, char in enumerate(cleaned):
        weight = 10 - i
        if i == 9 and char.upper() == "X":
            val = 10
        elif char.isdigit():
            val = int(char)
        else:
            return False
        total += val * weight
    return total % 11 == 0
