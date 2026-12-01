"""darija-nlp: open-source NLP tools for Moroccan Darija."""

from .transliterate import arabizi_to_arabic, arabic_to_arabizi
from .normalize import normalize
from .detect import detect_language
from .tokenize import tokenize

__all__ = [
    "arabizi_to_arabic",
    "arabic_to_arabizi",
    "normalize",
    "detect_language",
    "tokenize",
]
__version__ = "0.1.0"
