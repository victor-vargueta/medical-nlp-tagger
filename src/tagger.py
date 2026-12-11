import re
from pathlib import Path

AMBIGUOUS = {
    "ms": {
        "multiple sclerosis": {"multiple", "sclerosis", "longstanding", "stable"},
        "mental status": {"alert", "oriented"},
    },
    "pe": {
        "physical exam": {"gait", "steady", "tremor"},
        "pulmonary embolism": {"pulmonary", "embolism", "diagnosis", "evaluation"},
    },
}

TERMS = {"lisinopril": "MEDICATION", 
         "metformin": "MEDICATION", 
         "hypertension": "CONDITION", 
         "type 2 diabetes": "CONDITION", 
         "multiple sclerosis": "CONDITION", 
         "pulmonary embolism": "CONDITION", 
         "headache": "CONDITION",
         "increased thirst": "CONDITION",
         "leg stiffness": "CONDITION",
         "shortness of breath": "CONDITION",
         "sharp pain with breathing": "CONDITION",
         "fatigue": "CONDITION",
         "tachycardia": "CONDITION",
         "hypoxia": "CONDITION",
         "fever": "CONDITION",
         "chest pain": "CONDITION",
         "nausea": "CONDITION",
         "tremor": "CONDITION",
         "focal weakness": "CONDITION",
         "vision changes": "CONDITION",
         "bp": "ABBREVIATION",
         "hr": "ABBREVIATION",
         "htn": "ABBREVIATION", 
         "dm2": "ABBREVIATION",
         "sob": "ABBREVIATION",
         }

def find_entities(text):
    entities = []
    text = text.lower()
    for term, label in TERMS.items():
        pattern = r"\b" + re.escape(term) + r"\b"
        for m in re.finditer(pattern, text):
            entities.append((m.start(), m.end(), term, label))
    return sorted(entities)

for file in sorted(Path("data").glob("note_*.txt")):
    text = file.read_text()
    print(file.name)
    entities = find_entities(text)
    for start, end, term, label in entities:
        print(" ", start, end, term, label)
    
    
