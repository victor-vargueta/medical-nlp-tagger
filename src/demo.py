r"""Demo: tag one note (or any text) and print it in a readable way.

Usage (from the project root):
    py .\src\demo.py                       tags data\note_01.txt with v1 (regex)
    py .\src\demo.py data\note_03.txt      tags a specific note
    py .\src\demo.py --v2                  uses the spaCy tagger instead
    py .\src\demo.py --text "your text"    tags text you type in
"""

import argparse
from pathlib import Path

from tagger import find_entities

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_NOTE = ROOT / "data" / "note_01.txt"
NEGATED_SUFFIX = " (negated)"


def get_finder(use_v2):
    """Return the tagging function for the chosen engine."""
    if use_v2:
        # Imported here so v1 still runs even if spaCy is not installed.
        from tagger_spacy import find_entities_spacy
        return find_entities_spacy
    return find_entities


def tag_inline(text, entities):
    """Return the text with every entity wrapped like [fever | CONDITION]."""
    pieces = []
    cursor = 0
    for start, end, term, label in entities:
        if start < cursor:  # skip an entity that overlaps the previous one
            continue
        pieces.append(text[cursor:start])
        pieces.append(f"[{text[start:end]} | {label}]")
        cursor = end
    pieces.append(text[cursor:])
    return "".join(pieces)


def split_label(label):
    """Split a label into (base label, meaning or None, is_negated)."""
    negated = label.endswith(NEGATED_SUFFIX)
    if negated:
        label = label[: -len(NEGATED_SUFFIX)]
    base, _, rest = label.partition(" (")
    meaning = rest.rstrip(")") if rest else None
    return base, meaning, negated


def print_summary(text, entities):
    counts = {}
    negated_total = 0
    meanings = []
    for start, end, term, label in entities:
        base, meaning, negated = split_label(label)
        counts[base] = counts.get(base, 0) + 1
        if negated:
            negated_total += 1
        if meaning:
            meanings.append(f"{text[start:end].upper()} = {meaning}")

    print("Summary")
    print(f"  Entities: {len(entities)} total, {negated_total} negated")
    for base in sorted(counts):
        print(f"  {base}: {counts[base]}")
    for line in meanings:
        print(f"  Ambiguous: {line}")


def main():
    parser = argparse.ArgumentParser(description="Tag medical terms in a SOAP note.")
    parser.add_argument("note", nargs="?", default=str(DEFAULT_NOTE),
                        help="path to a note file (default: data/note_01.txt)")
    parser.add_argument("--text", help="tag this text instead of reading a file")
    parser.add_argument("--v2", action="store_true",
                        help="use the spaCy PhraseMatcher tagger")
    args = parser.parse_args()

    if args.text is not None:
        text = args.text
        name = "custom text"
    else:
        path = Path(args.note)
        text = path.read_text(encoding="utf-8-sig")
        name = path.name

    engine = "v2 spaCy" if args.v2 else "v1 regex"
    entities = get_finder(args.v2)(text)

    print(f"=== {name} ({engine}) ===")
    print()
    print(tag_inline(text, entities))
    print()
    print_summary(text, entities)


if __name__ == "__main__":
    main()