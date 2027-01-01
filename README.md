# darija-nlp
![Tests](https://github.com/karbabsaber-svg/darija-nlp/actions/workflows/tests.yml/badge.svg)

Open-source NLP tools for **Moroccan Darija**, a language spoken by more than 30 million people that has almost no tooling.

## Features

- **Arabizi ↔ Arabic transliteration**: `3lach` → `علاش`, `علاش` → `3lach`
- **Normalization**: removes diacritics and tatweel, unifies alef forms, shortens letter floods (`bzaaaaf` → `bzaaf`)
- **Tokenization** that keeps Arabizi digits (3, 7, 9) inside words
- **Language detection**: Darija vs Modern Standard Arabic vs French

## Install

```bash
pip install darija-nlp
```

## Usage

```python
from darija_nlp import arabizi_to_arabic, arabic_to_arabizi, normalize, tokenize, detect_language

arabizi_to_arabic("ana mzyan")    # "انا مزيان"
arabic_to_arabizi("علاش")         # "3lach"
normalize("BZAAAAF")              # "bzaaf"
tokenize("wach 3ndk?")            # ["wach", "3ndk", "?"]
detect_language("wach nta mzyan?")  # "darija"
```

## Status

Version 0.1: rule-based. Arabizi short vowels are ambiguous, so transliteration is a best guess.

## Roadmap

- [x] Exception dictionary for common words (`chokran` → `شكرا`), see `lexicon.py`
- [ ] Darija stopword list
- [ ] Open evaluation dataset of Arabizi/Arabic pairs
- [ ] Hugging Face tokenizer integration
- [ ] Statistical language detection model

## Contributing

Contributions are welcome, especially from Darija speakers. Check the issues labelled `good first issue`. Adding words to `lexicon.py` or to the dictionaries in `detect.py` is a great first PR.

## License

MIT
