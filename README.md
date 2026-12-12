# medical-nlp-tagger

A rule-based NLP tagger that finds medications, conditions, and abbreviations in synthetic clinical SOAP notes. It resolves ambiguous abbreviations (MS, PE) from context and marks negated findings ("denies chest pain"). Built in two versions, a plain Python regex tagger (v1) and a spaCy PhraseMatcher tagger (v2), then compared head to head.

**Not for clinical use.** All notes in this repo are synthetic and written for practice. The tagger is a learning project, not a medical device.

## Status

Phases 1 through 7 complete. v1 and v2 produce identical output on all five notes.

## Quick demo

```text
py .\src\demo.py data\note_03.txt
```

```text
=== note_03.txt (v1 regex) ===

S: Case 03 reports longstanding [multiple sclerosis | CONDITION] ([MS | ABBREVIATION (multiple sclerosis)]).
S: Reports mild [leg stiffness | CONDITION]; denies new [vision changes | CONDITION (negated)].
O: [PE | ABBREVIATION (physical exam)]: steady gait, no [tremor | CONDITION (negated)].
O: [HR | ABBREVIATION] 72/min; no acute distress noted.
A: [MS | ABBREVIATION (multiple sclerosis)], stable today.
A: No new neurologic symptoms reported.
P: Continue the care plan on file.
P: Review mobility symptoms at follow-up.

Summary
  Entities: 8 total, 2 negated
  ABBREVIATION: 4
  CONDITION: 4
  Ambiguous: MS = multiple sclerosis
  Ambiguous: PE = physical exam
  Ambiguous: MS = multiple sclerosis
```

More runs (v2, and a sentence with no clue words) are in [docs/demo_output.md](docs/demo_output.md).

## What it does

| Feature | How it works |
|---|---|
| Term tagging | Looks up 25 known terms (2 medications, 18 conditions, 5 abbreviations) in a dictionary, case insensitive. |
| Ambiguous abbreviations | MS and PE each have several meanings. Every meaning has a set of clue words, and the meaning with the best clue match nearby wins. With no clues the result is `unknown`. |
| Negation | If a cue word (no, not, never, denies, denied, without, negative) comes before a finding, the finding is marked `(negated)`. The scope ends at a breaker (but, however, except, although), a period, a semicolon, or a line break. |

### Labels

| Label | Meaning |
|---|---|
| `CONDITION` | A disease, symptom, or finding |
| `MEDICATION` | A drug name |
| `ABBREVIATION` | A medical abbreviation with one clear meaning (BP, HR, HTN) |
| `ABBREVIATION (meaning)` | MS or PE after disambiguation, for example `ABBREVIATION (physical exam)` |
| `... (negated)` | Added to any label when the finding is negated |

Rules in detail: [disambiguation](docs/disambiguation_rules.md) and [negation](docs/negation_rules.md).

## How to run

Commands are PowerShell. On other systems, use `python` in place of `py`.

```powershell
git clone https://github.com/victor-vargueta/medical-nlp-tagger.git
cd medical-nlp-tagger
py -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
py .\src\demo.py
```

| Command | What it does |
|---|---|
| `py .\src\demo.py` | Tags `data\note_01.txt` with v1 and prints inline tags plus a summary |
| `py .\src\demo.py data\note_04.txt` | Tags a specific note |
| `py .\src\demo.py --v2` | Uses the spaCy tagger instead |
| `py .\src\demo.py --text "Patient denies fever."` | Tags text you type in |
| `py .\src\tagger.py` | v1 on all five notes, one entity per line |
| `py .\src\tagger_spacy.py` | v2 on all five notes |
| `py .\src\compare.py` | Runs both on every note, checks they match, and times them |

spaCy is only needed for v2. It uses a blank English pipeline, so there is no model to download.

## Project structure

```text
medical-nlp-tagger/
  README.md
  requirements.txt
  data/
    note_01.txt to note_05.txt    synthetic 8 line SOAP notes
    answer_key.md                 expected tags for every note
  docs/
    disambiguation_rules.md       how MS and PE are resolved
    negation_rules.md             cues, breakers, and scope
    v1_vs_v2.md                   full comparison write-up
    demo_output.md                saved demo runs
  src/
    tagger.py                     v1, regex and dictionary tagger
    tagger_spacy.py               v2, spaCy PhraseMatcher tagger
    compare.py                    runs both versions and compares them
    demo.py                       readable demo with inline tags
```

## v1 vs v2

| | v1 (regex) | v2 (spaCy) |
|---|---|---|
| Matching | Regex over the raw text | `PhraseMatcher` over tokens |
| Ambiguity and negation | Own functions | v2 reuses v1's `disambiguate` and word lists, with a token based negation walk |
| Entities on all 5 notes | 44 | 44 |
| Negated | 10 | 10 |
| MS and PE meanings correct | 6 of 6 | 6 of 6 |
| Speed, all 5 notes | 1.04 ms | 1.94 ms |

The two versions return identical lists on every note. v2 is about 1.9 times slower at this size, which does not matter here. Details are in [docs/v1_vs_v2.md](docs/v1_vs_v2.md).

## Limitations

- Cues that come after the finding ("fever ruled out") are not handled.
- Uncertainty and history ("possible", "history of") are not handled.
- A negation cue carries across commas, so a positive finding later in the same sentence could be marked negated by mistake. This has not happened in the current notes.
- Vague negations such as "No acute distress" are intentionally left untagged.
- A term must be in the dictionary to be found. "Denies recent injury" is not tagged because `injury` is not a listed term.
- When two meanings of MS or PE tie on clue words, the first listed meaning wins. `stable` is a weak clue for MS.
- Untested: v1 treats every period as a scope breaker, including the one in "98.6", while spaCy keeps "98.6" as one token. The two versions could differ on a note with a decimal after a negation cue.
- Five short synthetic notes are a small test set. Matching the answer key here does not predict performance on real clinical text.

## Development

Built phase by phase, one branch and one pull request each.

| Phase | What was built | PR |
|---|---|---|
| 1 | Repo skeleton | #1 |
| 2 | Synthetic SOAP notes and answer key | #2 |
| 3 | Rule-based tagger | #3 |
| 4 | Ambiguous abbreviations (MS, PE) | #4 |
| 5 | Negation | #5 |
| 6 | spaCy v2 with PhraseMatcher | #6 |
| 7 | Demo and README polish | #7 |