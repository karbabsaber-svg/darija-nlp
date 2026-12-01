"""Exception dictionary: common Darija words whose standard spelling the rules can't guess.

Keys are lowercase Arabizi spellings, values are the usual Arabic-script spelling.
Several Arabizi variants can point to the same word. Contributions welcome!
"""

ARABIZI_EXCEPTIONS: dict[str, str] = {
    # Greetings and politeness
    "salam": "سلام",
    "chokran": "شكرا",
    "choukran": "شكرا",
    "chukran": "شكرا",
    "bslama": "بسلامة",
    "mrhba": "مرحبا",
    "marhba": "مرحبا",
    "3afak": "عافاك",
    "inchallah": "إن شاء الله",
    "nchallah": "إن شاء الله",
    "hamdoulah": "الحمد لله",
    "hamdolilah": "الحمد لله",
    "l7amdolilah": "الحمد لله",
    "sbah": "صباح",
    "msa": "مسا",
    # Yes / no / ok
    "wakha": "واخا",
    "safi": "صافي",
    "iyeh": "إيه",
    "wah": "واه",
    "la": "لا",
    "lla": "لا",
    # Time
    "daba": "دابا",
    "lyoum": "اليوم",
    "ghda": "غدا",
    "lbare7": "البارح",
    # Common words
    "sahbi": "صاحبي",
    "sa7bi": "صاحبي",
    "bzaf": "بزاف",
    "bzzaf": "بزاف",
    "zwin": "زوين",
    "flous": "فلوس",
    "khobz": "خبز",
    "atay": "أتاي",
    "tbib": "طبيب",
    "tomobil": "طوموبيل",
    "chno": "شنو",
    "chnou": "شنو",
    "ach": "آش",
    "lmaghrib": "المغرب",
    "lmghrib": "المغرب",
}

# Reverse lookup for Arabic -> Arabizi (first Arabizi spelling listed wins).
ARABIC_EXCEPTIONS: dict[str, str] = {}
for _latin, _arabic in ARABIZI_EXCEPTIONS.items():
    ARABIC_EXCEPTIONS.setdefault(_arabic, _latin)
