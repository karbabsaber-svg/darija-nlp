from darija_nlp import arabic_to_arabizi, arabizi_to_arabic, detect_language, normalize, tokenize


def test_arabizi_to_arabic():
    assert arabizi_to_arabic("3lach") == "علاش"
    assert arabizi_to_arabic("kifach") == "كيفاش"
    assert arabizi_to_arabic("bghit") == "بغيت"
    assert arabizi_to_arabic("ana mzyan") == "انا مزيان"


def test_arabic_to_arabizi():
    assert arabic_to_arabizi("علاش") == "3lach"
    assert arabic_to_arabizi("حتا") == "7ta"


def test_normalize():
    assert normalize("BZAAAAF") == "bzaaf"
    assert normalize("أنا   مزيـــان") == "انا مزيان"


def test_tokenize():
    assert tokenize("wach 3ndk?") == ["wach", "3ndk", "?"]


def test_detect_language():
    assert detect_language("wach nta mzyan?") == "darija"
    assert detect_language("واش كاين شي جديد") == "darija"
    assert detect_language("je ne suis pas là") == "french"
    assert detect_language("ماذا تريد هل انت هنا") in {"msa", "darija"}
    assert detect_language("") == "unknown"


def test_exception_dictionary():
    assert arabizi_to_arabic("chokran") == "شكرا"
    assert arabizi_to_arabic("safi wakha") == "صافي واخا"
    assert arabizi_to_arabic("inchallah") == "إن شاء الله"
    assert arabic_to_arabizi("شكرا") == "chokran"
    assert arabic_to_arabizi("إن شاء الله") == "inchallah"
    assert arabic_to_arabizi("شكرا بزاف") == "chokran bzaf"
