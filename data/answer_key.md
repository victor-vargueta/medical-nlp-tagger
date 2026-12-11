# Answer Key

All notes are synthetic. Entities are tagged as MEDICATION, CONDITION (diagnoses and symptoms), or ABBREVIATION.

## note_01.txt
- MEDICATION: lisinopril
- CONDITION: hypertension (spelled out), headache (positive)
- ABBREVIATION: HTN (hypertension), BP (blood pressure), HR (heart rate)
- NEGATIONS:
  - "Denies chest pain" negates chest pain
  - "no fever" negates fever
  - "No acute distress" negates acute distress (vague, not tagged)
  - "No other acute symptoms" negates other acute symptoms (vague, not tagged)

## note_02.txt
- MEDICATION: metformin
- CONDITION: type 2 diabetes (spelled out), increased thirst (positive)
- ABBREVIATION: DM2 (type 2 diabetes), SOB (shortness of breath), BP, HR
- NEGATIONS:
  - "No SOB" negates SOB (shortness of breath)
  - "denies nausea" negates nausea
  - "No signs of acute illness" negates acute illness (vague, not tagged)

## note_03.txt
- MEDICATION: none
- CONDITION: multiple sclerosis (spelled out), leg stiffness (positive)
- ABBREVIATION: HR
- AMBIGUOUS, per occurrence:
  - "multiple sclerosis (MS)" in the subjective line: MS = multiple sclerosis
  - bare "MS" in the assessment line: MS = multiple sclerosis (context: "stable today")
  - "PE: steady gait, no tremor": PE = physical exam (context: gait and tremor findings)
- NEGATIONS:
  - "denies new vision changes" negates vision changes
  - "no tremor" negates tremor
  - "no acute distress" negates acute distress (vague, not tagged)
  - "No new neurologic symptoms" negates neurologic symptoms (vague, not tagged)

## note_04.txt
- MEDICATION: none
- CONDITION: pulmonary embolism (spelled out), SOB written out as "sudden SOB" (see abbreviations), sharp pain with breathing (positive), tachycardia, hypoxia
- ABBREVIATION: SOB, HR, BP
- AMBIGUOUS, per occurrence:
  - "Pulmonary embolism (PE)" in the assessment line: PE = pulmonary embolism
  - bare "PE" in "Document evaluation for PE": PE = pulmonary embolism (context: "evaluation", diagnosis)
- NEGATIONS:
  - "No fever" negates fever
  - "denies recent injury" negates injury

## note_05.txt
- MEDICATION: none
- CONDITION: fatigue (positive)
- ABBREVIATION: BP, HR
- AMBIGUOUS, per occurrence:
  - bare "MS: alert and oriented": MS = mental status (context: "alert and oriented")
- NEGATIONS:
  - "Denies headache" negates headache
  - "no fever" negates fever
  - "without other acute symptoms" negates other acute symptoms (vague, not tagged)
  - "Negative for focal weakness" negates focal weakness

## Terms the dictionary should contain (excluding ms and pe)
- MEDICATION: lisinopril, metformin
- CONDITION: hypertension, type 2 diabetes, multiple sclerosis, pulmonary embolism, headache, increased thirst, leg stiffness, fatigue, tachycardia, hypoxia, fever, chest pain, nausea, tremor, focal weakness, vision changes
- ABBREVIATION: htn, dm2, sob, bp, hr