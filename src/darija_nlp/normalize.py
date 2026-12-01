"""Text normalization for Darija written in Arabic script or Arabizi."""

import re

_TASHKEEL = re.compile(r"[ؐ-ًؚ-ٰٟۖ-ۭ]")
_TATWEEL = "ـ"
_ALEF_VARIANTS = re.compile("[أإآ]")
_REPEATS = re.compile(r"(.)\1{2,}")  # "bzaaaaf" -> "bzaaf"


def normalize(text: str) -> str:
    """Lowercase, strip diacritics and tatweel, unify alef forms, shorten letter floods."""
    text = text.lower()
    text = _TASHKEEL.sub("", text).replace(_TATWEEL, "")
    text = _ALEF_VARIANTS.sub("ا", text)
    text = _REPEATS.sub(r"\1\1", text)
    return re.sub(r"\s+", " ", text).strip()
