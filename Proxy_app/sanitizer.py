import re
from fastapi import HTTPException


def sanitize_note(note: str | None) -> str | None:
    if note is None:
        return None

    cleaned_note = note.strip()

    cleaned_note = re.sub(r"\s+", " ", cleaned_note)

    suspicious_patterns = [
        r"<script.*?>.*?</script>",
        r"(--|;|/\*|\*/)",
        r"(\bDROP\b|\bDELETE\b|\bINSERT\b|\bUPDATE\b)",
    ]

    for pattern in suspicious_patterns:
        if re.search(pattern, cleaned_note, re.IGNORECASE):
            raise HTTPException(
                status_code=400,
                detail="Invalid input detected in note field"
            )

    return cleaned_note