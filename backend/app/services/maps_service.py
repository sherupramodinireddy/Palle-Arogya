import logging
import math
from typing import List
from urllib.parse import quote_plus

import requests
from app.config import GOOGLE_MAPS_API_KEY
from app.models.schemas import DoctorInfo


SPECIALIZATION_ALIASES = {
    'orthopedic doctor': 'Orthopedic Doctor',
    'orthopedist': 'Orthopedic Doctor',
    'ent': 'ENT Specialist',
    'ear nose throat specialist': 'ENT Specialist',
    'emergency': 'Emergency Medicine',
    'emergency doctor': 'Emergency Medicine',
    'general surgeon': 'General Surgeon',
    'general physician': 'General Physician',
}


def _normalize_specialization(specialization: str) -> str:
    cleaned = ' '.join((specialization or '').strip().split())
    return SPECIALIZATION_ALIASES.get(cleaned.lower(), cleaned or 'General Physician')


def _maps_search_url(specialization: str, latitude: float | None = None, longitude: float | None = None) -> str:
    query = quote_plus(f'{specialization} doctor near me')
    if latitude is not None and longitude is not None:
        return f'https://www.google.com/maps/search/?api=1&query={query}&center={latitude},{longitude}'
    return f'https://www.google.com/maps/search/?api=1&query={query}'


def _distance_km(from_latitude: float, from_longitude: float, to_latitude: float, to_longitude: float) -> float:
    earth_radius_km = 6371
    lat_delta = math.radians(to_latitude - from_latitude)
    lon_delta = math.radians(to_longitude - from_longitude)
    start_lat = math.radians(from_latitude)
    end_lat = math.radians(to_latitude)

    a = (
        math.sin(lat_delta / 2) ** 2
        + math.cos(start_lat) * math.cos(end_lat) * math.sin(lon_delta / 2) ** 2
    )
    return earth_radius_km * 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))


def _availability(place: dict) -> str:
    open_now = place.get('opening_hours', {}).get('open_now')
    if open_now is True:
        return 'Open now'
    if open_now is False:
        return 'Closed now'
    return 'Call to confirm'


def search_nearby_doctors(specialization: str, latitude: float, longitude: float, radius: int = 10000) -> List[DoctorInfo]:
    specialization = _normalize_specialization(specialization)
    if not GOOGLE_MAPS_API_KEY:
        logging.warning('GOOGLE_MAPS_API_KEY is not configured; cannot search live nearby doctors.')
        return []

    endpoint = 'https://maps.googleapis.com/maps/api/place/nearbysearch/json'
    payload = {
        'key': GOOGLE_MAPS_API_KEY,
        'location': f'{latitude},{longitude}',
        'radius': radius,
        'type': 'doctor',
        'keyword': specialization,
    }

    try:
        response = requests.get(endpoint, params=payload, timeout=10)
        response.raise_for_status()
        data = response.json()
        if data.get('status') not in {'OK', 'ZERO_RESULTS'}:
            logging.warning('Google Maps Places API returned %s: %s', data.get('status'), data.get('error_message'))
            return []

        results = []
        for place in data.get('results', [])[:4]:
            location = place.get('geometry', {}).get('location', {})
            place_latitude = location.get('lat')
            place_longitude = location.get('lng')
            distance = 'Nearby'
            if place_latitude is not None and place_longitude is not None:
                distance = f'{_distance_km(latitude, longitude, place_latitude, place_longitude):.1f} km'

            place_id = place.get('place_id')
            results.append(
                DoctorInfo(
                    name=place.get('name', specialization),
                    specialization=specialization,
                    distance=distance,
                    address=place.get('vicinity'),
                    latitude=place_latitude,
                    longitude=place_longitude,
                    rating=place.get('rating'),
                    availability=_availability(place),
                    phone=None,
                    maps_url=(
                        f'https://www.google.com/maps/place/?q=place_id:{place_id}'
                        if place_id
                        else _maps_search_url(specialization, latitude, longitude)
                    ),
                )
            )
        return results
    except Exception as exc:
        logging.warning('Google Maps Places API failed: %s', exc)
        return []
