from pathlib import Path

import spacy
from spacy.matcher import PhraseMatcher

from tagger import TERMS


nlp = spacy.blank("en")

matcher = PhraseMatcher(nlp.vocab, attr="LOWER")

for term, label in TERMS.items():
    matcher.add(label, [nlp.make_doc(term)])


def find_entities_spacy(text):
    doc = nlp(text)
    entities = []
    for match_id, start_tok, end_tok in matcher(doc):
        span = doc[start_tok:end_tok]
        label = nlp.vocab.strings[match_id]
        entities.append((span.start_char, span.end_char, span.text.lower(), label))
    return sorted(entities)


if __name__ == "__main__":
    for path in sorted(Path("data").glob("note_*.txt")):
        text = path.read_text(encoding="utf-8")
        print(path.name)
        for start, end, term, label in find_entities_spacy(text):
            print(start, end, term, label)