"""Heuristic language detection: Darija vs Modern Standard Arabic vs French."""

import re

from .normalize import normalize
from .tokenize import tokenize

DARIJA_LATIN = {
    "wach", "chno", "chnou", "bghit", "dyal", "dial", "kayn", "kayna", "mzyan",
    "bzaf", "bzzaf", "safi", "daba", "3lach", "fin", "kifach", "chi", "walou",
    "ghadi", "rah", "hna", "nta", "nti", "ntoma", "lyoum", "ghda", "khoya", "3afak",
}
DARIJA_ARABIC = {
    "واش", "شنو", "بغيت", "ديال", "كاين", "كاينة", "مزيان", "بزاف", "صافي",
    "دابا", "علاش", "فين", "كيفاش", "شي", "والو", "غادي", "راه", "هنا", "عفاك",
}
MSA_ARABIC = {"هل", "ماذا", "لماذا", "كيف", "الذي", "التي", "هذا", "هذه", "ليس", "سوف", "أريد", "اريد"}
FRENCH = {
    "le", "la", "les", "de", "des", "un", "une", "est", "et", "je", "tu", "il",
    "nous", "vous", "pas", "pour", "avec", "que", "qui", "dans", "sur", "mais",
}


def detect_language(text: str) -> str:
    """Return "darija", "msa", "french" or "unknown"."""
    tokens = [t for t in tokenize(normalize(text)) if t.isalnum()]
    if not tokens:
        return "unknown"
    darija = sum(t in DARIJA_LATIN or t in DARIJA_ARABIC for t in tokens)
    darija += sum(bool(re.search(r"[a-z][2379]|[2379][a-z]", t)) for t in tokens)
    scores = {
        "darija": darija,
        "msa": sum(t in MSA_ARABIC for t in tokens),
        "french": sum(t in FRENCH for t in tokens),
    }
    best = max(scores, key=scores.get)
    return best if scores[best] > 0 else "unknown"
