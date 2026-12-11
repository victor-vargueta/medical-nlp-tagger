from pathlib import Path
import spacy
from spacy.matcher import PhraseMatcher
from tagger import ( 
    TERMS,
    AMBIGUOUS,
    NEGATION_CUES,
    SCOPE_BREAKERS,
    disambiguate,
)

nlp = spacy.blank("en")

matcher = PhraseMatcher(nlp.vocab, attr="LOWER")

for term, label in TERMS.items():
    matcher.add(label, [nlp.make_doc(term)])

ambiguous_matcher = PhraseMatcher(nlp.vocab, attr="LOWER")
for abbrev in AMBIGUOUS:
    ambiguous_matcher.add(abbrev, [nlp.make_doc(abbrev)])

BREAKER_CHARS = {".", ";"}


def is_negated_spacy(doc, start_tok):
    """Walk backwards from the entity's first token on the same line.
    The first cue means negated; the first breaker means not negated."""
    for i in range(start_tok - 1, -1, -1):
        tok = doc[i]
        if "\n" in tok.text:  
            return False
        word = tok.lower_
        if word in NEGATION_CUES:
            return True
        if word in SCOPE_BREAKERS or word in BREAKER_CHARS:
            return False
    return False  


def add_negation(label, doc, start_tok):
    if is_negated_spacy(doc, start_tok):
        return f"{label} (negated)"
    return label


def find_entities_spacy(text):
    doc = nlp(text)
    lowered = text.lower()  
    entities = []

    for match_id, start_tok, end_tok in matcher(doc):
        span = doc[start_tok:end_tok]
        label = nlp.vocab.strings[match_id]
        label = add_negation(label, doc, start_tok)  
        entities.append((span.start_char, span.end_char, span.text.lower(), label))

    for match_id, start_tok, end_tok in ambiguous_matcher(doc):
        span = doc[start_tok:end_tok]
        abbrev = nlp.vocab.strings[match_id]
        meaning = disambiguate(abbrev, lowered, span.start_char, span.end_char)
        label = f"ABBREVIATION ({meaning})"
        label = add_negation(label, doc, start_tok)  # NEW
        entities.append((span.start_char, span.end_char, abbrev, label))

    return sorted(entities)


if __name__ == "__main__":
    for path in sorted(Path("data").glob("note_*.txt")):
        text = path.read_text(encoding="utf-8")
        print(path.name)
        for start, end, term, label in find_entities_spacy(text):
            print(start, end, term, label)