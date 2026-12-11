# v1 (regex) vs v2 (spaCy PhraseMatcher)

Phase 6 rebuilt the tagger with spaCy's `PhraseMatcher` and compared it with the rule-based v1. Both versions live in `src/`: `tagger.py` (v1) and `tagger_spacy.py` (v2). `src/compare.py` runs both on every note and reports the differences.

## Result

v2 produces exactly the same entities as v1 on all five notes: same positions, same terms, same labels.

| Note | v1 entities | v2 entities | Negated | MS/PE hits | Result |
|---|---|---|---|---|---|
| note_01.txt | 9 | 9 | 2 | 0 | match |
| note_02.txt | 8 | 8 | 2 | 0 | match |
| note_03.txt | 8 | 8 | 2 | 3 | match |
| note_04.txt | 10 | 10 | 1 | 2 | match |
| note_05.txt | 9 | 9 | 3 | 1 | match |
| Total | 44 | 44 | 10 | 6 | ALL MATCH |

This agrees with `data/answer_key.md`: all 6 MS/PE meanings are correct and exactly 10 entities are negated.

To reproduce, run `py .\src\compare.py` from the project root.

## Speed

Measured as the average time to tag all five notes once, over 200 passes, on my machine.

| Version | Time per pass over all notes |
|---|---|
| v1 regex | 1.04 ms |
| v2 spaCy | 1.94 ms |

v2 is about 1.9 times slower. The extra time comes from spaCy splitting every note into tokens before matching. Both are far too small to matter at this size, so speed is not a reason to prefer either version here.

## How the two versions differ

| Area | v1 (regex) | v2 (spaCy) |
|---|---|---|
| Matching terms | Loops over `TERMS` and runs one `\b` regex per term on the lowercased text | Builds one `PhraseMatcher` once, then finds every term in a single pass over the tokens |
| Case handling | Lowercases the whole text first | `attr="LOWER"` compares the lowercase form of each token, so the original text is kept |
| Word boundaries | `\b` in the regex | Whole tokens only, so `bp` cannot match inside a longer word |
| Positions | Character offsets from `re.finditer` | Token positions from the matcher, converted to character offsets with `span.start_char` and `span.end_char` |
| Ambiguous `ms` and `pe` | Regex hit, then `disambiguate` | Second `PhraseMatcher` keyed by the abbreviation, then the same `disambiguate` |
| Negation scan | Tokenizes the text before the entity with a regex and walks left to right, keeping a flag | Walks backwards over spaCy tokens from the entity and stops at the first cue (negated) or breaker (not negated) |
| Line limit for negation | Uses only the same line before the entity | Stops when it reaches a token containing a newline |

## What is shared

v2 imports `TERMS`, `AMBIGUOUS`, `NEGATION_CUES`, `SCOPE_BREAKERS` and `disambiguate` from `tagger.py`. The clue words and the cue words exist in one place, and the MS/PE logic is identical in both versions. Only the matching and the negation scan were rewritten.

## One known behavior difference

v1 treats every `.` as a scope breaker, including the one inside a number such as `98.6`. spaCy keeps `98.6` as one token, so v2 does not see a breaker there. No current note triggers this, and I have not tested a note that does, so it is a possible difference rather than a confirmed one.

## Known gaps (unchanged from v1)

* Cues after the entity ("fever ruled out") and uncertainty or history ("possible", "history of") are not handled.
* A cue carries across commas, so a positive entity later on the same line could be negated by mistake.
* `disambiguate` ties go to the first listed meaning, and `stable` is a weak clue for MS.
* Vague negations such as "No acute distress" are intentionally not tagged.

## Takeaway

For 25 fixed terms and five short notes, the regex version is simpler and faster, and the spaCy version is equal in accuracy. The reason to use spaCy is what it makes possible next: token-level patterns that can match on attributes, sentence boundaries for scoping negation, and a path to a trained model if the project grows beyond a fixed term list.