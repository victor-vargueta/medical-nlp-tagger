# Negation Rules

## Goal

Decide whether a tagged entity is being denied or ruled out, so that
"Denies chest pain" is not reported as the patient having chest pain.

## 1. Cue words

A cue word signals that what follows is absent. Cues are matched as whole
lowercase words, never as pieces of a longer word.

| Cue       | Example in a note                  |
|-----------|------------------------------------|
| no        | No fever today.                    |
| not       | Does not report nausea.            |
| never     | Never had chest pain.              |
| denies    | Denies chest pain.                 |
| denied    | Patient denied shortness of breath.|
| without   | Resting comfortably without SOB.   |
| negative  | Negative for pneumonia.            |

For "negative for", only the word "negative" is the cue. The word "for"
is ignored.

## 2. Rules

1. **Order:** the cue must appear before the entity. A cue after the
   entity does not count.
2. **Same line:** the cue and the entity must be on the same line of
   the note.
3. **Whole words only:** "no" must be its own word. It must not fire
   inside "normal", "nothing", or "knows".
4. **Scope breakers:** a negation stops reaching forward at any of these:
   the words "but", "however", "except", "although", or the characters
   "." and ";". An entity after a breaker is not negated by a cue before it.
5. **Entities only:** negation only changes entities that were already
   found. A cue with no entity after it does nothing, so "No acute
   distress" is still not tagged.
6. **Output:** a negated entity is still reported, with "(negated)"
   added to its label, for example `CONDITION (negated)`. It is not
   dropped, so the answer key can still check it.
7. **All labels:** the rule applies to every entity type (CONDITION,
   MEDICATION, ABBREVIATION), including the MS and PE meanings.

## 3. Cases from the answer key

Expected result for every negation in `data/answer_key.md`.

| Note | Phrase                          | Entity           | Expected                        |
|------|---------------------------------|------------------|---------------------------------|
| 01   | Denies chest pain               | chest pain       | CONDITION (negated)             |
| 01   | no fever                        | fever            | CONDITION (negated)             |
| 01   | No acute distress               | none             | not tagged (vague)              |
| 01   | No other acute symptoms         | none             | not tagged (vague)              |
| 02   | No SOB                          | sob              | ABBREVIATION (negated)          |
| 02   | denies nausea                   | nausea           | CONDITION (negated)             |
| 02   | No signs of acute illness       | none             | not tagged (vague)              |
| 03   | denies new vision changes       | vision changes   | CONDITION (negated)             |
| 03   | no tremor                       | tremor           | CONDITION (negated)             |
| 03   | no acute distress               | none             | not tagged (vague)              |
| 03   | No new neurologic symptoms      | none             | not tagged (vague)              |
| 04   | No fever                        | fever            | CONDITION (negated)             |
| 04   | denies recent injury            | injury           | not tagged (not in TERMS)       |
| 05   | Denies headache                 | headache         | CONDITION (negated)             |
| 05   | no fever                        | fever            | CONDITION (negated)             |
| 05   | without other acute symptoms    | none             | not tagged (vague)              |
| 05   | Negative for focal weakness     | focal weakness   | CONDITION (negated)             |

Total expected: **10 negated entities** (2 in note 01, 2 in note 02,
2 in note 03, 1 in note 04, 3 in note 05).

Cases that must stay un-negated:

* "PE: steady gait, no tremor" in note 03: `PE` is before the cue, so
  it stays `ABBREVIATION (physical exam)`.
* Every positive finding (headache in note 01, increased thirst, leg
  stiffness, fatigue, and so on) has no cue before it.

## 4. Known gaps (not handled in Phase 5)

* Cues that come after the entity ("fever ruled out", "cough: denied").
* Uncertainty and history ("history of", "possible", "rule out").
* A cue carries across commas, so a positive entity later on the same
  line, after a negated phrase, could be negated by mistake. Commas
  are not scope breakers because lists like "no fever, cough, or
  chills" need them to stay open. If Step 5 shows a wrong negation of
  this kind, revisit rule 4.
* Negated phrases that are not in `TERMS` are not tagged at all, such
  as "injury" in note 04.