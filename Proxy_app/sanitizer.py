import re
from fastapi import HTTPException

from Proxy_app.logger import security_logger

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
            security_logger.warning(
                f"[SECURITY] Suspicious input detected in note field | pattern={pattern}"
            )

            raise HTTPException(
                status_code=400,
                detail="Invalid input detected in note field"
            )

    return cleaned_note