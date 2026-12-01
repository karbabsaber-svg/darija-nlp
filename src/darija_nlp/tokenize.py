"""Simple tokenizer that keeps Arabizi digits (3, 7, 9...) inside words."""

import re

_TOKEN = re.compile(r"[\w']+|[^\w\s]", re.UNICODE)


def tokenize(text: str) -> list[str]:
    """Split text into word and punctuation tokens. "wach 3ndk?" -> ["wach", "3ndk", "?"]"""
    return _TOKEN.findall(text)
