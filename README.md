# Rural Health Connect

## Overview
Rural Health Connect is a hackathon-ready social impact project for rural healthcare. It focuses on early disease risk detection, doctor availability, and village-level health alerts. The system is designed for Telugu and English users and supports voice-based symptom reporting with AI-driven recommendations.

## Project Name
Suggested names:mv
- **ArogyaMitra**
- **GramHealth AI**
- **SwasthyaSetu**

## Core Features

### 1. AI Early Disease Risk Predictor
- User enters symptoms in Telugu or English.
- AI predicts possible diseases and risk level.
- Recommends whether immediate medical attention is needed.
- Example output:
  - Possible: Dengue, Viral Fever
  - Risk: Medium
  - Recommendation: Visit a physician within 24 hours.

### 2. Doctor Availability & Appointment Finder
- Shows nearby doctors, PHCs, hospitals.
- Displays availability status.
- Allows appointment booking or phone/contact request.
- Example:
  - Dr. Ramesh
  - General Physician
  - Available: 4 PM - 8 PM
  - Distance: 5 km

### 3. Village Health Alert System
- Tracks disease trends from symptom reports.
- Alerts villagers when outbreaks are detected.
- Example alert:
  - ⚠️ Dengue cases increasing in your village.
  - Use mosquito nets and avoid stagnant water.

## Why This Can Win a Hackathon
Rural Health Connect combines:
1. AI for disease prediction
2. Healthcare accessibility
3. Public health intelligence

Impact:
- Helps rural populations detect illnesses earlier.
- Supports doctors and PHCs with smarter referrals.
- Can reduce delayed treatment and disease outbreaks.

## Technology Stack
- **FastAPI** for the symptom analyzer and prediction API
- **Python** for AI, symptom extraction, and translation
- **Node.js** for doctor availability and appointment services
- **PostgreSQL** for healthcare data and analytics
- **Maps integration** for nearby doctor/location display
- **GIS/Location data** for village health alerts

## User Flow
1. User speaks in Telugu or types symptoms.
2. The system converts speech to text.
3. AI extracts symptoms and predicts disease risk.
4. The app suggests doctor type and nearby available providers.
5. Village health intelligence tracks patterns and sends alerts.

## Team
- Akshaya
- Pramodini

## Quick Start
1. Clone the repository.
2. Install Python dependencies and Node dependencies.
3. Run the FastAPI backend for disease prediction.
4. Run the Node.js service for doctor availability.
5. Launch the frontend UI or test APIs directly.

## Notes
This project is focused on feasibility, impact, and rural accessibility for a hackathon deliverable.