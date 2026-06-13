# ArogyaMitra AI – Rural Health Connect

## Executive Summary
ArogyaMitra AI is an AI-powered rural healthcare platform for Indian villages, built to help rural citizens understand early health symptoms, receive disease risk assessments, find doctors, check doctor availability, and monitor village-level disease trends. The platform is voice-enabled, mobile-friendly, and supports Telugu and English for low-literacy users.

## Problem Statement
Rural citizens often ignore early symptoms, delay treatment, lack local language healthcare information, and have trouble finding the right doctor or available provider. Without community health intelligence, outbreaks remain undetected until they escalate.

## Goals
- Enable Telugu and English voice symptom reporting.
- Provide AI-driven disease risk assessments.
- Recommend relevant doctor specializations and availability.
- Detect village symptom trends and outbreak signals.
- Deliver accessible health guidance and reminders.

## Scope
### In Scope
- Telugu/English speech recognition.
- Symptom extraction and disease prediction.
- Risk level classification and recommendation.
- Doctor recommendation and availability lookup.
- Village health dashboard and outbreak alerts.
- Medicine reminder support.
- Streamlit frontend and FastAPI backend.
- PostgreSQL for data storage.

### Out of Scope
- Live video consultations.
- Payment or insurance processing.
- Full offline-first mobile capability.
- Government system integration.

## User Personas
- Rural citizens and farmers who need simple health guidance.
- Elderly users who prefer voice and large buttons.
- Women and children caregivers seeking doctor recommendations.
- Doctors and PHCs needing patient context.
- Health workers and government officials monitoring village trends.

## User Stories
- As a rural user, I want to speak symptoms in Telugu so I can receive advice without typing.
- As a caregiver, I want a doctor recommendation so I can know who to consult.
- As an elderly user, I want both voice and text results so I can understand guidance.
- As a health worker, I want village trend alerts so I can detect outbreaks.
- As a patient, I want medicine reminders so I can follow my treatment schedule.

## Functional Requirements
- Accept Telugu and English voice input and convert it to text.
- Extract symptom information from user speech or typed text.
- Predict possible disease conditions and classify risk.
- Return recommendations and a medical disclaimer.
- Recommend doctor specialization and display provider availability.
- Aggregate anonymous village reports and detect outbreak patterns.
- Provide preventive alerts and visual trend charts.
- Store medicine reminder schedules and trigger notifications.

## Non Functional Requirements
- Mobile-first responsive interface.
- Support poor rural network conditions.
- Deliver responses under 5 seconds.
- Provide Telugu and English language support.
- Securely handle health-related data.
- Maintain accessible UI for low literacy.
- Scalable design for future growth.

## Acceptance Criteria
- Users can submit Telugu voice symptoms and receive a valid prediction.
- The system returns disease risk and recommendations within 5 seconds.
- Doctor recommendations include specialization, availability, and contact.
- Village dashboard shows trends and triggers alerts based on reports.
- The UI includes a medical disclaimer stating results are not a diagnosis.

## Success Metrics
- Voice symptom conversion success rate.
- Prediction API latency <= 5 seconds.
- Number of doctor recommendations generated per symptom report.
- Village alert activation when outbreak thresholds are simulated.
- User flow completion rate in under three clicks.

## Risks
- Speech recognition errors for Telugu could degrade experience.
- Prediction accuracy is limited by lightweight models.
- Doctor availability data may become stale.
- Rural network issues may slow voice uploads.
- Misinterpretation of advice could lead to liability.

## Assumptions
- Basic internet access exists in target rural areas.
- Users can access a mobile device or tablet.
- The team can seed doctor and village data for demo purposes.
- Symptom extraction will cover common rural conditions.
- Village identity can be captured via selection or geolocation.

## Future Scope
- Add offline/edge support for symptom capture.
- Integrate SMS/WhatsApp alerts and reminders.
- Connect with government PHC appointment systems.
- Expand AI models with localized healthcare data.
- Add richer GIS mapping and navigation.
- Extend to additional Indian languages.
