# ArogyaMitra AI – Task Breakdown

## Frontend Tasks
1. Build Streamlit UI shell
   - Create main layout and navigation tabs.
   - Add language selection for Telugu and English.
   - Priority: High
   - Effort: 3 hours
   - Dependencies: None

2. Implement voice input panel
   - Add audio upload/record controls.
   - Display transcript and loading state.
   - Priority: High
   - Effort: 4 hours
   - Dependencies: Backend STT endpoint

3. Create prediction results view
   - Show conditions, risk, recommendation, and disclaimer.
   - Add doctor recommendation summary.
   - Priority: High
   - Effort: 3 hours
   - Dependencies: Backend prediction endpoint

4. Doctor finder interface
   - List doctors with specialization, availability, distance, contact.
   - Add appointment request button.
   - Priority: Medium
   - Effort: 4 hours
   - Dependencies: Backend doctor endpoint

5. Village health dashboard
   - Display trend charts, report counts, alerts.
   - Priority: Medium
   - Effort: 4 hours
   - Dependencies: Backend dashboard endpoint

6. Medicine reminder flow
   - Form for medicine name, schedule, reminder type.
   - List active reminders.
   - Priority: Low
   - Effort: 3 hours
   - Dependencies: Backend reminder endpoint

## Backend Tasks
1. Set up FastAPI project
   - Create app structure, routing, CORS, error handling.
   - Priority: High
   - Effort: 2 hours
   - Dependencies: None

2. Build speech-to-text endpoint
   - Accept audio payload and invoke Whisper STT.
   - Return normalized transcript.
   - Priority: High
   - Effort: 5 hours
   - Dependencies: AI STT module

3. Create symptom extraction service
   - Parse transcripts to extract symptom entities.
   - Support Telugu and English keyword matching.
   - Priority: High
   - Effort: 4 hours
   - Dependencies: Symptom mapping data

4. Implement disease prediction API
   - Map symptoms to conditions and assign risk.
   - Return doctor specialization and recommendation.
   - Priority: High
   - Effort: 5 hours
   - Dependencies: Symptom extraction

5. Implement doctor recommendation API
   - Load seeded doctor data.
   - Match symptom-derived specializations.
   - Return availability and distance.
   - Priority: Medium
   - Effort: 4 hours
   - Dependencies: Doctor data, prediction output

6. Implement village analytics endpoint
   - Aggregate reports by village.
   - Compute trends and alert conditions.
   - Priority: Medium
   - Effort: 4 hours
   - Dependencies: Database schema, report ingestion

7. Medicine reminder endpoints
   - Create and list reminders.
   - Priority: Low
   - Effort: 3 hours
   - Dependencies: Database

## Database Tasks
1. Design PostgreSQL schema
   - Create tables for symptom reports, doctors, alerts, reminders.
   - Priority: High
   - Effort: 3 hours
   - Dependencies: Backend data model

2. Seed doctor dataset
   - Create sample doctors with specialization and availability.
   - Priority: High
   - Effort: 2 hours
   - Dependencies: Doctor recommendation

3. Build analytics queries
   - Implement village trend aggregations and thresholds.
   - Priority: Medium
   - Effort: 3 hours
   - Dependencies: Backend analytics endpoint

## AI Tasks
1. Integrate Whisper STT
   - Add audio handling and transcription.
   - Validate Telugu and English accuracy.
   - Priority: High
   - Effort: 5 hours
   - Dependencies: Backend STT endpoint

2. Develop symptom extraction logic
   - Create keyword and pattern matcher for common symptoms.
   - Normalize terms across Telugu and English.
   - Priority: High
   - Effort: 4 hours
   - Dependencies: Symptom mapping

3. Build disease prediction engine
   - Implement rule-based scoring for target conditions.
   - Define risk thresholds and recommendation rules.
   - Priority: High
   - Effort: 5 hours
   - Dependencies: Symptom extraction

4. Add text-to-speech response
   - Generate Telugu/English voice responses.
   - Return audio to frontend.
   - Priority: Medium
   - Effort: 4 hours
   - Dependencies: Prediction output

## Analytics Tasks
1. Implement outbreak detection rules
   - Define thresholds for village alerts.
   - Create logic for rising symptom patterns.
   - Priority: Medium
   - Effort: 3 hours
   - Dependencies: Symptom reports

2. Build village dashboard view
   - Summarize daily/weekly report counts.
   - Show trending conditions and alerts.
   - Priority: Medium
   - Effort: 3 hours
   - Dependencies: Backend analytics endpoint

## Testing Tasks
1. Unit tests for backend services
   - Test symptom extraction, prediction, and doctor matching.
   - Priority: High
   - Effort: 4 hours
   - Dependencies: Backend services

2. Integration tests for API flows
   - Validate voice input to prediction to doctor recommendation.
   - Priority: Medium
   - Effort: 4 hours
   - Dependencies: Backend and AI

3. UI functional tests
   - Validate Streamlit flows and result rendering.
   - Priority: Medium
   - Effort: 3 hours
   - Dependencies: Frontend implementation

4. Accessibility checks
   - Verify large buttons, readable text, and voice prompts.
   - Priority: Low
   - Effort: 2 hours
   - Dependencies: Frontend UI

## Deployment Tasks
1. Create Dockerfiles
   - Build backend and frontend containers.
   - Priority: Medium
   - Effort: 3 hours
   - Dependencies: Completed apps

2. Configure Docker Compose
   - Run backend, frontend, and PostgreSQL locally.
   - Priority: Medium
   - Effort: 2 hours
   - Dependencies: Dockerfiles, database

3. Write deployment guide
   - Document setup and demo deployment steps.
   - Priority: Low
   - Effort: 2 hours
   - Dependencies: Completed app

## Priority Levels
- High: MVP-critical for hackathon demo.
- Medium: Important completeness features.
- Low: Nice-to-have enhancements.

## Estimated Effort
- Frontend: 21 hours
- Backend: 27 hours
- Database: 8 hours
- AI: 18 hours
- Analytics: 6 hours
- Testing: 13 hours
- Deployment: 7 hours

## Dependency Mapping
- Voice UI depends on STT backend.
- Prediction service depends on symptom extraction.
- Doctor recommendation depends on prediction and doctor data.
- Village dashboard depends on symptom reports.
- Reminder UI depends on backend reminder API.
- Deployment depends on backend, frontend, and DB schema.
