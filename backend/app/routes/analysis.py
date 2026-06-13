from fastapi import APIRouter, HTTPException

from app.models.schemas import AnalyzeResult, SymptomRequest
from app.services.gemini_service import analyze_symptoms

router = APIRouter()


@router.post('/analyze', response_model=AnalyzeResult)
async def analyze(request: SymptomRequest):
    text = request.text.strip()
    if not text:
        raise HTTPException(status_code=400, detail='Please provide symptoms.')

    result = analyze_symptoms(text, request.language)
    return {
        'original_text': text,
        'translated_text': None,
        'prediction': result,
    }
