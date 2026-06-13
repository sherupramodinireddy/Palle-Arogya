from fastapi import APIRouter, HTTPException

from app.models.schemas import DoctorSearchResult, LocationRequest
from app.services.maps_service import search_nearby_doctors

router = APIRouter()


@router.post('/doctors', response_model=DoctorSearchResult)
async def find_doctors(request: LocationRequest):
    if not request.specialization or request.latitude is None or request.longitude is None:
        raise HTTPException(status_code=400, detail='specialization, latitude, and longitude are required')

    doctors = search_nearby_doctors(
        specialization=request.specialization,
        latitude=request.latitude,
        longitude=request.longitude,
        radius=request.radius,
    )
    return {'doctors': doctors}
