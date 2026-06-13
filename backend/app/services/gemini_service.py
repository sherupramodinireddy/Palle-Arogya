import json
import logging
import re
from typing import Dict

from app.config import GEMINI_API_KEY
from app.services.disease_service import (
    extract_symptoms,
    predict_diseases,
    estimate_risk,
    select_specialization,
    health_advice,
)

try:
    import google.generativeai as genai
except ImportError:  # pragma: no cover
    genai = None


DEFAULT_PROMPT = '''You are a rural healthcare AI assistant for villages in India.
Accept patient symptom text in English, Telugu, or Hindi and return JSON only.
Extract symptoms, predict possible diseases, estimate risk level, recommend doctor specialization, and provide short health advice.

Respond with structured JSON exactly like this:
{
  "symptoms": ["fever", "headache"],
  "possible_diseases": ["Viral Fever", "Dengue"],
  "risk_level": "Medium",
  "doctor_specialization": "General Physician",
  "health_advice": "Visit a physician within 24 hours."
}
'''


def _parse_json_response(raw: str) -> Dict[str, object] | None:
    cleaned = raw.strip()
    fenced_match = re.search(r'```(?:json)?\s*(.*?)\s*```', cleaned, re.DOTALL | re.IGNORECASE)
    if fenced_match:
        cleaned = fenced_match.group(1).strip()

    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        object_match = re.search(r'\{.*\}', cleaned, re.DOTALL)
        if not object_match:
            return None
        try:
            return json.loads(object_match.group(0))
        except json.JSONDecodeError:
            return None


def _call_gemini(text: str, language: str) -> Dict[str, object] | None:
    if genai is None or not GEMINI_API_KEY:
        return None
    try:
        genai.configure(api_key=GEMINI_API_KEY)
        prompt = DEFAULT_PROMPT + f"\nInput:\n{text}\n"
        model = genai.GenerativeModel('gemini-1.5-flash')
        response = model.generate_content(
            prompt,
            generation_config={'response_mime_type': 'application/json'},
        )
        raw = response.text if hasattr(response, 'text') else str(response)
        return _parse_json_response(raw)
    except Exception as exc:
        logging.warning('Gemini request failed: %s', exc)
        return None


def analyze_symptoms(text: str, language: str = 'en') -> Dict[str, object]:
    analysis_text = text

    gemini_result = _call_gemini(analysis_text, language)
    if gemini_result:
        result = {
            'symptoms': gemini_result.get('symptoms', []),
            'possible_diseases': gemini_result.get('possible_diseases', []),
            'risk_level': gemini_result.get('risk_level', 'Low'),
            'doctor_specialization': gemini_result.get('doctor_specialization', select_specialization(extract_symptoms(analysis_text))),
            'health_advice': gemini_result.get('health_advice', health_advice(estimate_risk(extract_symptoms(analysis_text)))),
            'translated_text': None,
        }
    else:
        symptoms = extract_symptoms(analysis_text)
        diseases = predict_diseases(symptoms)
        risk = estimate_risk(symptoms)
        doctor_specialization = select_specialization(symptoms)
        advice = health_advice(risk)

        result = {
            'symptoms': symptoms,
            'possible_diseases': diseases,
            'risk_level': risk,
            'doctor_specialization': doctor_specialization,
            'health_advice': advice,
            'translated_text': None,
        }

    return result
