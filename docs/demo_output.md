# Demo output

Real output from `src/demo.py` on the synthetic notes. Tags are written as [text | LABEL]. All data is synthetic; none of it is clinical.

## 1. Ambiguity and negation (v1, regex)

Command: `py .\src\demo.py data\note_03.txt`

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

Both MS mentions resolve to multiple sclerosis, PE resolves to physical exam, and two findings are marked negated.

## 2. Same note with v2 (spaCy)

Command: `py .\src\demo.py data\note_03.txt --v2`

```text
=== note_03.txt (v2 spaCy) ===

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

Identical tags to v1; only the header line differs.

## 3. Custom text with no clue words

Command: `py .\src\demo.py --text "Patient denies fever. MS exam normal."`

```text
=== custom text (v1 regex) ===

Patient denies [fever | CONDITION (negated)]. [MS | ABBREVIATION (unknown)] exam normal.

Summary
  Entities: 2 total, 1 negated
  ABBREVIATION: 1
  CONDITION: 1
  Ambiguous: MS = unknown
```

With no clue words nearby, MS stays unresolved instead of guessing.
