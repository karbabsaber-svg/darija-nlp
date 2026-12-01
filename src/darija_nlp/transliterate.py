"""Rule-based transliteration between Arabizi (Latin script) and Arabic script."""

import re

from .lexicon import ARABIC_EXCEPTIONS, ARABIZI_EXCEPTIONS

# Longest patterns first so digraphs win over single letters.
_ARABIZI_TO_AR = [
    ("ch", "ش"), ("sh", "ش"), ("kh", "خ"), ("gh", "غ"), ("ou", "و"),
    ("th", "ث"), ("dh", "ذ"),
    ("2", "ء"), ("3", "ع"), ("5", "خ"), ("7", "ح"), ("9", "ق"), ("8", "ه"),
    ("a", "ا"), ("b", "ب"), ("d", "د"), ("f", "ف"), ("g", "ڭ"), ("h", "ه"),
    ("i", "ي"), ("j", "ج"), ("k", "ك"), ("l", "ل"), ("m", "م"), ("n", "ن"),
    ("o", "و"), ("u", "و"), ("q", "ق"), ("r", "ر"), ("s", "س"), ("t", "ت"),
    ("w", "و"), ("x", "كس"), ("y", "ي"), ("z", "ز"), ("v", "ڤ"), ("p", "پ"),
    ("e", ""),  # short vowel, usually not written in Arabic script
]

_AR_TO_ARABIZI = {
    "ا": "a", "أ": "a", "إ": "i", "آ": "a", "ء": "2", "ؤ": "2", "ئ": "2",
    "ب": "b", "ت": "t", "ث": "t", "ج": "j", "ح": "7", "خ": "kh", "د": "d",
    "ذ": "d", "ر": "r", "ز": "z", "س": "s", "ش": "ch", "ص": "s", "ض": "d",
    "ط": "t", "ظ": "d", "ع": "3", "غ": "gh", "ف": "f", "ق": "9", "ك": "k",
    "ڭ": "g", "گ": "g", "ل": "l", "م": "m", "ن": "n", "ه": "h", "ة": "a",
    "و": "ou", "ي": "i", "ى": "a", "ڤ": "v", "پ": "p",
}

_PATTERN = re.compile("|".join(re.escape(p) for p, _ in _ARABIZI_TO_AR))
_MAP = dict(_ARABIZI_TO_AR)


def _word_to_arabic(word: str) -> str:
    if word in ARABIZI_EXCEPTIONS:
        return ARABIZI_EXCEPTIONS[word]
    out = _PATTERN.sub(lambda m: _MAP[m.group(0)], word)
    # A word starting with a vowel needs an alef carrier: "ila" -> "ايلا" rather than "يلا".
    if word[:1] in "iuo" and out:
        out = "ا" + out
    return out


def arabizi_to_arabic(text: str) -> str:
    """Convert Arabizi text such as "3lach" into Arabic script ("علاش").

    Rule-based: short vowels are ambiguous in Arabizi, so output is a best guess.
    """
    return re.sub(r"[a-z0-9]+", lambda m: _word_to_arabic(m.group(0)), text.lower())


def arabic_to_arabizi(text: str) -> str:
    """Convert Arabic-script Darija into Arabizi ("علاش" -> "3lach")."""
    for arabic in sorted(ARABIC_EXCEPTIONS, key=len, reverse=True):
        if " " in arabic:  # multi-word expressions like "إن شاء الله"
            text = text.replace(arabic, ARABIC_EXCEPTIONS[arabic])

    def word(m: re.Match) -> str:
        w = m.group(0)
        return ARABIC_EXCEPTIONS.get(w) or "".join(_AR_TO_ARABIZI.get(ch, ch) for ch in w)

    return re.sub(r"[؀-ۿ]+", word, text)
