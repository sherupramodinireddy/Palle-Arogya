from dataclasses import dataclass
import re
from typing import Dict, List, Set


@dataclass(frozen=True)
class DiseasePattern:
    name: str
    symptoms: Set[str]
    specialization: str
    risk: str = 'Medium'


SYMPTOM_KEYWORDS: Dict[str, List[str]] = {
    'fever': ['fever', 'temperature', 'high temperature', 'జ్వరం'],
    'chills': ['chills', 'shivering', 'చలి', 'వణుకు'],
    'headache': ['headache', 'head pain', 'migraine', 'తలనొప్పి'],
    'body pain': ['body pain', 'body aches', 'muscle pain', 'శరీర నొప్పి', 'ఒళ్ళు నొప్పి'],
    'fatigue': ['fatigue', 'tiredness', 'weakness', 'బలహీనత', 'అలసట'],
    'cough': ['cough', 'dry cough', 'దగ్గు'],
    'cold': ['cold', 'runny nose', 'sneezing', 'జలుబు', 'ముక్కు కారడం', 'తుమ్ములు'],
    'sore throat': ['sore throat', 'throat pain', 'గొంతు నొప్పి'],
    'breathing difficulty': ['breathing problem', 'breathlessness', 'shortness of breath', 'difficulty breathing', 'శ్వాస ఇబ్బంది'],
    'wheezing': ['wheezing', 'whistling breath', 'గురక శ్వాస'],
    'chest pain': ['chest pain', 'heart pain', 'pain in heart', 'ఛాతి నొప్పి', 'గుండె నొప్పి'],
    'palpitations': ['palpitations', 'fast heartbeat', 'irregular heartbeat', 'గుండె దడ'],
    'sweating': ['sweating', 'cold sweat', 'sweat', 'చెమట'],
    'high blood pressure': ['high bp', 'high blood pressure', 'hypertension', 'బీపీ ఎక్కువ'],
    'stomach pain': ['stomach pain', 'abdominal pain', 'belly pain', 'కడుపు నొప్పి'],
    'vomiting': ['vomiting', 'vomit', 'వాంతులు'],
    'nausea': ['nausea', 'వికారం'],
    'diarrhea': ['diarrhea', 'loose motions', 'loose stools', 'విరేచనాలు'],
    'constipation': ['constipation', 'మలబద్ధకం'],
    'acidity': ['acidity', 'heartburn', 'gastric', 'gas', 'ఆమ్లత్వం'],
    'blood in stool': ['blood in stool', 'bloody stool', 'మలంలో రక్తం'],
    'burning urination': ['burning urine', 'burning urination', 'urine burning', 'మూత్రంలో మంట'],
    'frequent urination': ['frequent urination', 'passing urine often', 'తరచుగా మూత్రం'],
    'back pain': ['back pain', 'lower back pain', 'నడుము నొప్పి'],
    'joint pain': ['joint pain', 'knee pain', 'shoulder pain', 'సంధి నొప్పి', 'మోకాలి నొప్పి'],
    'swelling': ['swelling', 'వాపు'],
    'rash': ['rash', 'skin rash', 'red spots', 'దద్దుర్లు', 'చర్మంపై మచ్చలు'],
    'itching': ['itching', 'itchy skin', 'దురద'],
    'skin infection': ['skin infection', 'boils', 'pus', 'చర్మ ఇన్ఫెక్షన్'],
    'dizziness': ['dizziness', 'giddiness', 'vertigo', 'తల తిరగడం'],
    'fainting': ['fainting', 'passed out', 'స్పృహ తప్పడం'],
    'seizure': ['seizure', 'fits', 'convulsion', 'ఫిట్స్'],
    'confusion': ['confusion', 'disoriented', 'గందరగోళం'],
    'blurred vision': ['blurred vision', 'vision problem', 'కంటి చూపు మసక'],
    'eye pain': ['eye pain', 'red eye', 'కంటి నొప్పి', 'కంటి ఎరుపు'],
    'ear pain': ['ear pain', 'ear discharge', 'చెవి నొప్పి'],
    'tooth pain': ['tooth pain', 'toothache', 'దంత నొప్పి'],
    'anxiety': ['anxiety', 'panic', 'fear', 'ఆందోళన'],
    'sadness': ['depression', 'sadness', 'low mood', 'నిరాశ'],
    'pregnancy pain': ['pregnancy pain', 'pregnant pain', 'bleeding in pregnancy', 'pregnancy bleeding', 'pregnant bleeding', 'గర్భధారణ నొప్పి'],
    'missed period': [
        'missed period',
        'missed periods',
        'irregular period',
        'irregular periods',
        'period pain',
        'no period',
        'no periods',
        'not getting period',
        'not getting periods',
        'periods late',
        'late period',
        'late periods',
        'period delay',
        'period delayed',
        'periods delayed',
        'menstruation delayed',
        'menstrual problem',
        'menses delayed',
        'not got periods',
        'did not get periods',
        'నెలసరి సమస్య',
    ],
    'child fever': ['child fever', 'baby fever', 'kid fever', 'బిడ్డకు జ్వరం'],
    'weight loss': ['weight loss', 'losing weight', 'బరువు తగ్గడం'],
    'excessive thirst': ['excessive thirst', 'too much thirst', 'ఎక్కువ దాహం'],
    'snake bite': ['snake bite', 'సర్పదంశం', 'పాము కాటు'],
    'injury': ['injury', 'wound', 'cut', 'bleeding', 'గాయం', 'రక్తస్రావం'],
    'burn': ['burn', 'burn injury', 'కాలిన గాయం'],
}

ADDITIONAL_SYMPTOM_KEYWORDS: Dict[str, List[str]] = {
    'fever': ['बुखार', 'तेज बुखार', 'జ్వరం'],
    'headache': ['सिरदर्द', 'తలనొప్పి'],
    'body pain': ['शरीर दर्द', 'बदन दर्द', 'శరీర నొప్పి'],
    'cough': ['खांसी', 'सूखी खांसी', 'దగ్గు'],
    'breathing difficulty': [
        'सांस लेने में दिक्कत',
        'सांस फूलना',
        'सांस की तकलीफ',
        'శ్వాస ఇబ్బంది',
    ],
    'chest pain': ['सीने में दर्द', 'छाती में दर्द', 'ఛాతి నొప్పి', 'గుండె నొప్పి'],
    'vomiting': ['उल्टी', 'వాంతులు'],
    'dizziness': ['चक्कर', 'తల తిరగడం'],
    'fainting': ['unconsciousness', 'unconscious', 'बेहोशी', 'बेहोश', 'స్పృహ తప్పడం'],
    'seizure': ['दौरा', 'मिर्गी का दौरा', 'ఫిట్స్'],
    'confusion': [
        'stroke symptoms',
        'face drooping',
        'arm weakness',
        'speech difficulty',
        'भ्रम',
        'स्ट्रोक के लक्षण',
        'బ్రెయిన్ స్ట్రోక్ లక్షణాలు',
    ],
    'pregnancy pain': ['गर्भावस्था में दर्द', 'गर्भावस्था में खून', 'గర్భధారణ నొప్పి'],
    'snake bite': ['सांप काटना', 'పాము కాటు'],
    'injury': [
        'severe bleeding',
        'heavy bleeding',
        'गंभीर रक्तस्राव',
        'तेज खून',
        'గాయం',
        'తీవ్ర రక్తస్రావం',
    ],
    'burn': ['severe burn', 'severe burns', 'जलना', 'गंभीर जलन', 'కాలిన గాయం', 'తీవ్ర కాలిన గాయం'],
}

for symptom, variants in ADDITIONAL_SYMPTOM_KEYWORDS.items():
    SYMPTOM_KEYWORDS.setdefault(symptom, []).extend(variants)


DISEASE_PATTERNS: List[DiseasePattern] = [
    DiseasePattern('Heart Attack / Angina', {'chest pain', 'breathing difficulty', 'sweating', 'palpitations'}, 'Cardiologist', 'High'),
    DiseasePattern('Hypertension', {'high blood pressure', 'headache', 'dizziness', 'chest pain'}, 'Cardiologist', 'Medium'),
    DiseasePattern('Asthma', {'breathing difficulty', 'wheezing', 'cough'}, 'Pulmonologist', 'High'),
    DiseasePattern('Pneumonia', {'fever', 'cough', 'breathing difficulty', 'chest pain'}, 'Pulmonologist', 'High'),
    DiseasePattern('Tuberculosis', {'cough', 'fever', 'weight loss', 'fatigue'}, 'Pulmonologist', 'High'),
    DiseasePattern('Common Cold', {'cold', 'sore throat', 'cough', 'headache'}, 'General Physician', 'Low'),
    DiseasePattern('Viral Fever', {'fever', 'headache', 'body pain', 'fatigue'}, 'General Physician', 'Medium'),
    DiseasePattern('Dengue', {'fever', 'body pain', 'rash', 'headache'}, 'General Physician', 'High'),
    DiseasePattern('Malaria', {'fever', 'chills', 'body pain', 'vomiting'}, 'General Physician', 'High'),
    DiseasePattern('Typhoid', {'fever', 'stomach pain', 'headache', 'diarrhea'}, 'General Physician', 'Medium'),
    DiseasePattern('COVID / Flu-like Illness', {'fever', 'cough', 'sore throat', 'body pain', 'breathing difficulty'}, 'General Physician', 'Medium'),
    DiseasePattern('Gastritis / Acidity', {'stomach pain', 'acidity', 'nausea', 'vomiting'}, 'Gastroenterologist', 'Low'),
    DiseasePattern('Food Poisoning', {'stomach pain', 'vomiting', 'diarrhea', 'fever'}, 'Gastroenterologist', 'Medium'),
    DiseasePattern('Gastroenteritis', {'diarrhea', 'vomiting', 'stomach pain', 'fever'}, 'Gastroenterologist', 'Medium'),
    DiseasePattern('Appendicitis', {'stomach pain', 'vomiting', 'fever'}, 'General Surgeon', 'High'),
    DiseasePattern('Piles / Rectal Bleeding', {'blood in stool', 'constipation', 'stomach pain'}, 'Gastroenterologist', 'Medium'),
    DiseasePattern('Urinary Tract Infection', {'burning urination', 'frequent urination', 'fever', 'stomach pain'}, 'Urologist', 'Medium'),
    DiseasePattern('Kidney Stone', {'back pain', 'burning urination', 'vomiting', 'stomach pain'}, 'Urologist', 'High'),
    DiseasePattern('Diabetes Warning Signs', {'excessive thirst', 'frequent urination', 'fatigue', 'weight loss'}, 'Endocrinologist', 'Medium'),
    DiseasePattern('Migraine', {'headache', 'nausea', 'blurred vision', 'dizziness'}, 'Neurologist', 'Medium'),
    DiseasePattern('Stroke Warning Signs', {'dizziness', 'confusion', 'blurred vision', 'fainting'}, 'Neurologist', 'High'),
    DiseasePattern('Epilepsy / Seizure Disorder', {'seizure', 'fainting', 'confusion'}, 'Neurologist', 'High'),
    DiseasePattern('Vertigo', {'dizziness', 'nausea', 'ear pain'}, 'ENT Specialist', 'Medium'),
    DiseasePattern('Ear Infection', {'ear pain', 'fever', 'dizziness'}, 'ENT Specialist', 'Medium'),
    DiseasePattern('Eye Infection / Conjunctivitis', {'eye pain', 'blurred vision'}, 'Ophthalmologist', 'Medium'),
    DiseasePattern('Dental Infection', {'tooth pain', 'swelling', 'fever'}, 'Dentist', 'Medium'),
    DiseasePattern('Skin Allergy', {'rash', 'itching', 'swelling'}, 'Dermatologist', 'Low'),
    DiseasePattern('Skin Infection', {'skin infection', 'rash', 'fever', 'swelling'}, 'Dermatologist', 'Medium'),
    DiseasePattern('Arthritis / Joint Inflammation', {'joint pain', 'swelling', 'fatigue'}, 'Orthopedic Doctor', 'Medium'),
    DiseasePattern('Back Strain / Spine Problem', {'back pain', 'joint pain'}, 'Orthopedic Doctor', 'Low'),
    DiseasePattern('Fracture / Wound Injury', {'injury', 'swelling', 'body pain'}, 'Orthopedic Doctor', 'High'),
    DiseasePattern('Burn Injury', {'burn', 'skin infection', 'body pain'}, 'General Surgeon', 'High'),
    DiseasePattern('Pregnancy Complication', {'pregnancy pain', 'missed period', 'stomach pain', 'dizziness'}, 'Gynecologist', 'High'),
    DiseasePattern('Menstrual / Hormonal Problem', {'missed period', 'stomach pain', 'fatigue'}, 'Gynecologist', 'Medium'),
    DiseasePattern('Possible Pregnancy', {'missed period', 'nausea', 'fatigue'}, 'Gynecologist', 'Medium'),
    DiseasePattern('Childhood Fever / Pediatric Infection', {'child fever', 'fever', 'cough', 'vomiting'}, 'Pediatrician', 'Medium'),
    DiseasePattern('Anxiety / Panic Episode', {'anxiety', 'palpitations', 'breathing difficulty', 'chest pain'}, 'Psychiatrist', 'Medium'),
    DiseasePattern('Depression Symptoms', {'sadness', 'fatigue', 'anxiety'}, 'Psychiatrist', 'Medium'),
    DiseasePattern('Snake Bite Emergency', {'snake bite', 'swelling', 'bleeding'}, 'Emergency Medicine', 'High'),
]

SPECIALIZATION_MAP = {
    pattern.name: pattern.specialization for pattern in DISEASE_PATTERNS
}

URGENT_SYMPTOMS = {
    'chest pain',
    'breathing difficulty',
    'fainting',
    'seizure',
    'confusion',
    'snake bite',
    'pregnancy pain',
    'blood in stool',
    'injury',
    'burn',
}

COMMON_SYMPTOMS = {
    'fever',
    'chills',
    'headache',
    'body pain',
    'fatigue',
    'cold',
}

SYMPTOM_SPECIALIZATION_PRIORITY = {
    'fever': 'General Physician',
    'chills': 'General Physician',
    'headache': 'General Physician',
    'body pain': 'General Physician',
    'fatigue': 'General Physician',
    'cough': 'Pulmonologist',
    'cold': 'General Physician',
    'sore throat': 'ENT Specialist',
    'chest pain': 'Cardiologist',
    'palpitations': 'Cardiologist',
    'high blood pressure': 'Cardiologist',
    'breathing difficulty': 'Pulmonologist',
    'wheezing': 'Pulmonologist',
    'stomach pain': 'Gastroenterologist',
    'blood in stool': 'Gastroenterologist',
    'burning urination': 'Urologist',
    'frequent urination': 'Urologist',
    'seizure': 'Neurologist',
    'confusion': 'Neurologist',
    'blurred vision': 'Ophthalmologist',
    'eye pain': 'Ophthalmologist',
    'ear pain': 'ENT Specialist',
    'tooth pain': 'Dentist',
    'rash': 'Dermatologist',
    'itching': 'Dermatologist',
    'joint pain': 'Orthopedic Doctor',
    'back pain': 'Orthopedic Doctor',
    'pregnancy pain': 'Gynecologist',
    'missed period': 'Gynecologist',
    'child fever': 'Pediatrician',
    'anxiety': 'Psychiatrist',
    'sadness': 'Psychiatrist',
    'snake bite': 'Emergency Medicine',
    'injury': 'Emergency Medicine',
    'burn': 'Emergency Medicine',
}

SINGLE_SYMPTOM_DISEASES = {
    'fever': ['Viral Fever', 'Malaria', 'Typhoid'],
    'chills': ['Malaria', 'Viral Fever'],
    'headache': ['Migraine', 'Viral Fever', 'Hypertension'],
    'body pain': ['Viral Fever', 'Dengue'],
    'fatigue': ['Viral Fever', 'Diabetes Warning Signs'],
    'cough': ['Common Cold', 'Asthma', 'Tuberculosis'],
    'cold': ['Common Cold', 'COVID / Flu-like Illness'],
    'sore throat': ['Common Cold', 'COVID / Flu-like Illness'],
    'breathing difficulty': ['Asthma', 'Pneumonia', 'Heart Attack / Angina'],
    'chest pain': ['Heart Attack / Angina', 'Hypertension', 'Anxiety / Panic Episode'],
    'palpitations': ['Heart Attack / Angina', 'Anxiety / Panic Episode', 'Hypertension'],
    'stomach pain': ['Gastritis / Acidity', 'Food Poisoning', 'Appendicitis'],
    'vomiting': ['Food Poisoning', 'Gastroenteritis', 'Gastritis / Acidity'],
    'diarrhea': ['Gastroenteritis', 'Food Poisoning', 'Typhoid'],
    'burning urination': ['Urinary Tract Infection', 'Kidney Stone'],
    'back pain': ['Back Strain / Spine Problem', 'Kidney Stone'],
    'joint pain': ['Arthritis / Joint Inflammation', 'Back Strain / Spine Problem'],
    'rash': ['Skin Allergy', 'Skin Infection', 'Dengue'],
    'itching': ['Skin Allergy', 'Skin Infection'],
    'dizziness': ['Vertigo', 'Migraine', 'Hypertension'],
    'seizure': ['Epilepsy / Seizure Disorder', 'Stroke Warning Signs'],
    'blurred vision': ['Eye Infection / Conjunctivitis', 'Migraine', 'Stroke Warning Signs'],
    'ear pain': ['Ear Infection', 'Vertigo'],
    'tooth pain': ['Dental Infection'],
    'anxiety': ['Anxiety / Panic Episode', 'Depression Symptoms'],
    'missed period': ['Menstrual / Hormonal Problem', 'Possible Pregnancy', 'Pregnancy Complication'],
    'child fever': ['Childhood Fever / Pediatric Infection'],
    'snake bite': ['Snake Bite Emergency'],
    'injury': ['Fracture / Wound Injury'],
    'burn': ['Burn Injury'],
}


def _contains_token(normalized: str, token: str) -> bool:
    token = token.lower()
    if token.isascii():
        return re.search(rf'\b{re.escape(token)}\b', normalized) is not None
    return token in normalized


def extract_symptoms(text: str) -> List[str]:
    normalized = text.lower()
    symptoms = []
    for symptom, variants in SYMPTOM_KEYWORDS.items():
        if any(_contains_token(normalized, token) for token in variants):
            symptoms.append(symptom)
    return symptoms or ['unclassified symptom']


def _pattern_score(symptoms: Set[str], pattern: DiseasePattern) -> float:
    matches = symptoms.intersection(pattern.symptoms)
    if not matches:
        return 0
    coverage = len(matches) / len(pattern.symptoms)
    return len(matches) + coverage


def predict_diseases(symptoms: List[str]) -> List[str]:
    symptom_set = set(symptoms)
    if len(symptom_set) == 1:
        only_symptom = next(iter(symptom_set))
        if only_symptom in SINGLE_SYMPTOM_DISEASES:
            return SINGLE_SYMPTOM_DISEASES[only_symptom]

    scored_patterns = [
        (_pattern_score(symptom_set, pattern), len(symptom_set.intersection(pattern.symptoms)), pattern)
        for pattern in DISEASE_PATTERNS
    ]
    matches = [
        pattern.name
        for score, match_count, pattern in sorted(scored_patterns, key=lambda item: item[0], reverse=True)
        if match_count >= 2
    ]
    if matches:
        return matches[:5]

    single_symptom_matches = [
        pattern.name
        for score, match_count, pattern in sorted(scored_patterns, key=lambda item: item[0], reverse=True)
        if match_count == 1
    ]
    return single_symptom_matches[:3] or ['Needs Clinical Evaluation']


def estimate_risk(symptoms: List[str]) -> str:
    symptom_set = set(symptoms)
    if symptom_set.intersection(URGENT_SYMPTOMS):
        return 'High'

    matched_risks = []
    for pattern in DISEASE_PATTERNS:
        score = _pattern_score(symptom_set, pattern)
        if pattern.risk == 'High' and score >= 2:
            matched_risks.append(pattern.risk)
        elif pattern.risk != 'High' and score >= 1.25:
            matched_risks.append(pattern.risk)
    if 'High' in matched_risks:
        return 'High'
    if 'Medium' in matched_risks or len(symptom_set) >= 3:
        return 'Medium'
    return 'Low'


def select_specialization(symptoms: List[str]) -> str:
    priority_order = [
        'chest pain',
        'palpitations',
        'high blood pressure',
        'breathing difficulty',
        'seizure',
        'confusion',
        'fainting',
        'snake bite',
        'pregnancy pain',
        'blood in stool',
        'injury',
        'burn',
    ]
    for symptom in priority_order:
        if symptom in symptoms and symptom in SYMPTOM_SPECIALIZATION_PRIORITY:
            return SYMPTOM_SPECIALIZATION_PRIORITY[symptom]

    for symptom in symptoms:
        if symptom in COMMON_SYMPTOMS:
            continue
        if symptom in SYMPTOM_SPECIALIZATION_PRIORITY:
            return SYMPTOM_SPECIALIZATION_PRIORITY[symptom]

    for symptom in symptoms:
        if symptom in SYMPTOM_SPECIALIZATION_PRIORITY:
            return SYMPTOM_SPECIALIZATION_PRIORITY[symptom]

    disease = predict_diseases(symptoms)[0]
    return SPECIALIZATION_MAP.get(disease, 'General Physician')


def health_advice(risk: str) -> str:
    if risk == 'High':
        return 'Seek urgent medical care now, especially if symptoms are severe, sudden, or worsening.'
    if risk == 'Medium':
        return 'Consult the recommended doctor within 24 hours and monitor symptoms closely.'
    return 'Rest, drink fluids, and consult a doctor if symptoms persist or worsen.'
