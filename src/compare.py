import time
from pathlib import Path

from tagger import AMBIGUOUS, find_entities
from tagger_spacy import find_entities_spacy


def count_negated(entities):
    return sum(1 for e in entities if e[3].endswith("(negated)"))


def count_ambiguous(entities):
    return sum(1 for e in entities if e[2] in AMBIGUOUS)


def time_it(func, texts, repeats=200):
    """Average milliseconds to tag every note once."""
    start = time.perf_counter()
    for _ in range(repeats):
        for text in texts:
            func(text)
    return (time.perf_counter() - start) / repeats * 1000


def main():
    texts = []
    all_match = True
    total_v1 = total_v2 = total_neg = total_amb = 0

    print(f"{'note':<14}{'v1':>5}{'v2':>5}{'neg':>5}{'ms/pe':>7}  result")
    for path in sorted(Path("data").glob("note_*.txt")):
        text = path.read_text(encoding="utf-8")
        texts.append(text)

        v1 = find_entities(text)
        v2 = find_entities_spacy(text)
        same = v1 == v2
        all_match = all_match and same

        total_v1 += len(v1)
        total_v2 += len(v2)
        total_neg += count_negated(v2)
        total_amb += count_ambiguous(v2)

        result = "match" if same else "DIFFERENT"
        print(
            f"{path.name:<14}{len(v1):>5}{len(v2):>5}"
            f"{count_negated(v2):>5}{count_ambiguous(v2):>7}  {result}"
        )
        if not same:
            for e in sorted(set(v1) - set(v2)):
                print("   only in v1:", e)
            for e in sorted(set(v2) - set(v1)):
                print("   only in v2:", e)

    print(f"{'total':<14}{total_v1:>5}{total_v2:>5}{total_neg:>5}{total_amb:>7}")
    print()
    print("ALL NOTES MATCH" if all_match else "DIFFERENCES FOUND")

    ms_v1 = time_it(find_entities, texts)
    ms_v2 = time_it(find_entities_spacy, texts)
    print(f"v1 regex : {ms_v1:.2f} ms per pass over all notes")
    print(f"v2 spaCy : {ms_v2:.2f} ms per pass over all notes")


if __name__ == "__main__":
    main()