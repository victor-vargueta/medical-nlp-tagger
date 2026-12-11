from html import entities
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

NEGATION_CUES = {"no", "not", "never", "denies", "denied", "without", "negative"}

SCOPE_BREAKERS = {"but", "however", "except", "although"}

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

def disambiguate(abbrev, text, start, end):
    line_start = text.rfind("\n", 0, start) + 1
    line_end = text.find("\n", end)
    if line_end == -1:
        line_end = len(text)
    words = set(re.findall(r"[a-z]+", text[line_start:line_end]))

    best_meaning = "unknown"
    best_score = 0
    for meaning, clues in AMBIGUOUS[abbrev].items():
        score = len(words & clues)
        if score > best_score:
            best_meaning = meaning
            best_score = score
    return best_meaning

def is_negated(text, start):
    line_start = text.rfind("\n", 0, start) + 1   
    before = text[line_start:start].lower()                
    tokens = re.findall(r"[a-z]+|[.;]", before)   

    negated = False
    for token in tokens:                          
        if token in NEGATION_CUES:
            negated = True                       
        elif token in SCOPE_BREAKERS or token in {".", ";"}:
            negated = False                       
    return negated

def find_entities(text):
    entities = []
    text = text.lower()
    for term, label in TERMS.items():
        pattern = r"\b" + re.escape(term) + r"\b"
        for m in re.finditer(pattern, text):
            entities.append((m.start(), m.end(), term, label))
    
    for abbrev in AMBIGUOUS:
        pattern = r"\b" + re.escape(abbrev) + r"\b"
        for m in re.finditer(pattern, text):
            meaning = disambiguate(abbrev, text, m.start(), m.end())
            entities.append((m.start(), m.end(), abbrev, f"ABBREVIATION ({meaning})"))
            
    marked = []
    for start, end, term, label in entities:
        if is_negated(text, start):
            label = f"{label} (negated)"
        marked.append((start, end, term, label))
    return sorted(marked)

if __name__ == "__main__":
    
    for file in sorted(Path("data").glob("note_*.txt")):
        text = file.read_text()
        print(file.name)
        entities = find_entities(text)
        for start, end, term, label in entities:
            print(" ", start, end, term, label)
    
    