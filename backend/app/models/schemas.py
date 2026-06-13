from pydantic import BaseModel, Field
from typing import List, Optional

class SymptomRequest(BaseModel):
    text: str = Field(..., example='I have fever and headache for two days')
    language: str = Field('en', description='Source language code')

class LocationRequest(BaseModel):
    specialization: str = Field(..., description='Doctor specialization to search for')
    latitude: float = Field(..., description='Latitude of the patient location')
    longitude: float = Field(..., description='Longitude of the patient location')
    radius: int = Field(10000, description='Search radius in meters')

class DoctorInfo(BaseModel):
    name: str
    specialization: str
    distance: str
    address: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    rating: Optional[float]
    availability: str
    phone: Optional[str]
    maps_url: Optional[str]

class PredictionResponse(BaseModel):
    symptoms: List[str]
    possible_diseases: List[str]
    risk_level: str
    doctor_specialization: str
    health_advice: str
    translated_text: Optional[str] = None

class AnalyzeResult(BaseModel):
    original_text: str
    translated_text: Optional[str] = None
    prediction: PredictionResponse

class DoctorSearchResult(BaseModel):
    doctors: List[DoctorInfo]
