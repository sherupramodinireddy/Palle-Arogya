# ArogyaMitra AI – Implementation Plan

## System Architecture
ArogyaMitra AI uses a modular architecture:
- Frontend: Streamlit for mobile-friendly UI.
- Backend: FastAPI for REST services.
- Database: PostgreSQL for reports, doctors, reminders, and analytics.
- AI: Whisper STT, symptom extraction, disease prediction, risk classification, TTS.
- Analytics: outbreak detection and village dashboard.

This architecture supports a rapid 48-hour hackathon MVP with clear separation between presentation, logic, and data.

## Frontend Architecture
### Components
- Language selector (Telugu / English)
- Voice input panel
- Symptom transcript preview
- Prediction result card
- Doctor recommendation list
- Village health dashboard
- Medicine reminder manager

### Behavior
- Record or upload audio and submit it to the backend.
- Display instant feedback and loading states.
- Provide both text and voice results.
- Keep navigation simple and accessible.

## Backend Architecture
### Services
- `SpeechService`: handles audio processing and transcription.
- `SymptomService`: extracts symptom entities.
- `PredictionService`: maps symptoms to conditions and risk.
- `DoctorService`: recommends specializations and providers.
- `AlertService`: detects village trends and generates alerts.
- `ReminderService`: manages medicine schedules.

### API Endpoints
- POST `/api/v1/symptoms/voice`
- POST `/api/v1/symptoms/text`
- GET `/api/v1/doctors`
- GET `/api/v1/dashboard/village`
- POST `/api/v1/reminders`
- GET `/api/v1/reminders`

## AI Architecture
### Speech-to-Text
- Use Whisper STT or a local open-source Telugu/English model.
- Normalize transcripts before symptom extraction.

### Symptom Extraction
- Implement rule-based NLP with keyword matching.
- Support both Telugu and English symptom phrases.

### Disease Prediction
- Use a symptom-to-disease knowledge base.
- Score conditions and return the top likely matches.
- Include risk level classification.

### Text-to-Speech
- Generate Telugu/English voice responses.
- Provide audio output alongside text.

## Database Design
### Tables
- `symptom_reports`
- `doctors`
- `village_alerts`
- `medicine_reminders`

### Schema Notes
- Index village fields for aggregation.
- Keep doctor data simple with location and availability.
- Store prediction metadata for analytics.

## API Design
### Request/Response Contracts
- Use JSON payloads with Pydantic validation.
- Standardize responses with status, data, and message fields.
- Provide meaningful error messages.

### Example
Request to `/api/v1/symptoms/voice`
```
{
  "language": "te",
  "audio_base64": "..."
}
```
Response
```
{
  "status": "success",
  "data": {
    "transcript": "నాకు రెండు రోజులుగా జ్వరం ఉంది",
    "symptoms": ["fever", "headache"],
    "possible_conditions": ["Viral Fever", "Dengue"],
    "risk_level": "Medium",
    "recommendation": "Visit a physician within 24 hours.",
    "doctor_specialization": "General Physician"
  }
}
```

## Folder Structure
```
/specs/rural-health-connect/
├── spec.md
├── plan.md
├── tasks.md
├── backend/
│   ├── app/main.py
│   ├── app/api/routes.py
│   ├── app/api/schemas.py
│   ├── app/services/
│   ├── app/models/db_models.py
│   ├── app/db/database.py
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   ├── app.py
│   ├── ui_components.py
│   └── assets/
├── ai/
│   ├── stt.py
│   ├── symptom_extractor.py
│   ├── disease_predictor.py
│   ├── risk_classifier.py
│   └── tts.py
├── data/
│   ├── symptom_mapping.json
│   └── doctors_seed.csv
└── infra/
    ├── docker-compose.yml
    └── deploy.sh
```

## Deployment Strategy
- Use Docker containers for backend and frontend.
- Deploy PostgreSQL locally or on managed cloud service.
- Expose Streamlit via HTTP for mobile devices.
- Keep service endpoints secure and accessible.

## Security Considerations
- Use HTTPS in production.
- Sanitize audio and text inputs.
- Show a clear medical disclaimer.
- Store only essential health data.

## Development Phases
### Phase 1: Build Core MVP
- Set up backend and database.
- Implement STT, symptom extraction, and prediction.
- Build frontend voice symptom flow.
- Seed doctor data and doctor recommendations.

### Phase 2: Add Analytics
- Implement village health dashboard.
- Add outbreak detection rules.
- Add medicine reminder persistence.

### Phase 3: Polish and Demo
- Improve UI accessibility.
- Add Telugu voice response.
- Test end-to-end flows.
- Prepare demo and documentation.

## MVP Scope
- Voice symptom analysis
- Disease risk prediction
- Doctor recommendation
- Village outbreak dashboard
- Medicine reminders

## Post-Hackathon Roadmap
- Add SMS/WhatsApp alerts.
- Add offline caching.
- Integrate with PHC appointment systems.
- Improve AI accuracy with local data.
- Expand to more languages.
