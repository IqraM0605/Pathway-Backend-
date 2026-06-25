# GlobalPathways Backend ML Architecture

```mermaid
flowchart TB
  subgraph FE[Frontend]
    A[Onboarding form / formData] -->|POST /pathways/predict| B[Backend API]
    A --> A2[formData fields]
  end

  subgraph BE[Backend]
    B --> C[backend/app/routers/pathways.py]
    C --> D[backend/app/services/pathway_service.py]
    D --> E[backend/app/ml/engine.py]
    E --> F{ML model loading}
    F -->|bundle| G[ultimate_career_engine.pkl]
    F -->|fallback| H[unified_ai_engine.pkl]
    F -->|fallback| I[professional_without_experience.pkl]
    D --> J[Rule-based inference]
    E --> K[decision_model]
    E --> L[career_model]
    E --> M[market_model]
  end

  subgraph OUTPUT[Output]
    D --> N[Recommendation cards]
    N --> O[ResultsPage.jsx]
  end

  A2 -->|payload| C
  K -->|abroad/local + confidence| D
  L -->|salary estimate| D
  M -->|country market scores| D
  J -->|career_label + fallback rules| D
```

## 1. Overview
This document explains how the backend receives onboarding data from the frontend, how the ML models are loaded and used, and how the final pathway recommendations are generated.

## 2. Entry points and request flow
- Frontend sends a POST request to `/pathways/predict`.
- The request payload is the entire `formData` object from `frontend/src/context/AppContext.jsx`.
- The backend router for this endpoint is `backend/app/routers/pathways.py`.
- The backend service that handles prediction is `backend/app/services/pathway_service.py`.
- The ML logic lives in `backend/app/ml/engine.py`.

## 3. Backend prediction endpoint
- Endpoint: `POST /pathways/predict`
- Router: `backend/app/routers/pathways.py`
- Service method: `pathway_service.run_prediction(payload)`
- Payload validation: `backend/app/schemas/pathway.py` via `PredictRequest`

## 4. Frontend fields used for prediction
The backend uses these fields from the frontend payload:
- `country`
- `educationalDetails`
- `skills`
- `yearsExperience`
- `currentRole`
- `currentStatus`
- `preferredCountries`
- `preferWorkOrStudy`
- `financialGoals`
- `loanCapacity`
- `financialStatus`
- `timeAvailability`
- `riskTolerance`
- `workLifeBalance`
- `lifestyle`
- `preferredUniversities`
- `preferredCareer`
- `priorities`
- `openToOtherCountries`

Fields sent by the frontend but not used in prediction include:
- `firstName`
- `lastName`
- `email`
- `mobile`
- `dob`
- `resumeFile`
- `resumeParsed`

## 5. Model artifacts and loading
The ML engine attempts to load artifacts from `backend/app/ml/models/`.

### Primary bundle
- `ultimate_career_engine.pkl`
  - `decision_model`
  - `career_model`
  - `market_model`
  - `market_scaler`
  - `country_economic_data`
  - `country_metadata`

### Fallback bundle
- `unified_ai_engine.pkl`
  - `no_experience_model`
  - `career_results_model`

### Individual fallback models
- `professional_without_experience.pkl`
- `career_model.pkl`

If none of these files are available, the engine falls back to rule-based logic so the API still responds.

## 6. What each model does
### `decision_model`
- Predicts whether the user should `move_abroad` or `stay_local`.
- Produces confidence from `predict_proba` when available.
- If the model is missing, fallback rules are used.

### `career_model`
- Used for salary prediction.
- It is a regression model, not a career label classifier.
- The salary prediction feeds the financial metrics for pathway scoring.

### `market_model`
- Scores country viability based on country economic features.
- Helps rank destination countries and determine match score.

## 7. Feature extraction for ML
The engine builds the feature matrix in `_extract_features(user)` using:
- `experience` from `yearsExperience`
- `skill_count` from `skills`
- constant placeholders:
  - `salary = 0.002`
  - `GDP_per_Capita = 2694.74`
  - `demand_score = 0.5`

It also adds model-specific columns when required by `decision_model`:
- One-hot `EdLevel...` columns from `educationalDetails.degree`
- One-hot `Country...` columns from `country`

The full feature set may therefore include:
- experience
- skill_count
- salary (placeholder)
- GDP_per_Capita (placeholder)
- demand_score (placeholder)
- education one-hot flags
- country one-hot flags

## 8. Decision prediction flow
`engine.predict_decision(user)` performs:
1. Build features via `_extract_features(user)`.
2. Call `decision_model.predict_proba(features)` or `decision_model.predict(features)`.
3. Determine `is_abroad` based on predicted probability or label.
4. Generate `confidence` as a percentage.
5. Adjust decision using `riskTolerance`:
   - High risk increases confidence and may flip to abroad.
   - Low risk decreases confidence and may force stay local.
6. Derive `career_label` using rule-based logic in `_infer_career_label(user)`.

## 9. Rule-based career label inference
`_infer_career_label(user)` uses these fields:
- `preferredCareer`
- `currentRole`
- `skills`

It returns one of:
- `ML Engineer`
- `Data Scientist`
- `Software Engineer`
- `Product Manager`
- `Data Analyst`
- `Solutions Architect`
- `Business Analyst`

This is not ML output; it is based on explicit text matching.

## 10. Pathway building
`engine.build_pathways(user, is_abroad, confidence, career_label)` constructs recommendation cards using:
- ML outputs: `is_abroad`, `confidence`
- Rule-based career label
- Country market scores from `market_model`
- Salary prediction from `career_model`
- User preferences, including work/study choice, budget, timeline, lifestyle, safety, and priorities

### Key logic points
- `preferWorkOrStudy` selects pathway types such as:
  - Study + New Career
  - Study + Current Career
  - New Career based on transferable skills
  - Stay Local variants
- `preferredCountries` boosts selected countries in ranking.
- `financialStatus` and `loanCapacity` set budget and influence pathway scores.
- `timeAvailability` can exclude study-heavy paths if the user needs a fast track.
- `lifestyle` and `workLifeBalance` adjust country scores.
- `priorities` changes score weights between confidence, market fit, and skills.
- `preferredUniversities` filters universities for study-focused pathways.

### Outputs
The response contains:
- `success`
- `confidence`
- `mainDecision` (MOVE ABROAD or STAY LOCAL)
- `results` array of 3 pathway cards

Each result card includes:
- `rank`
- `category`
- `type`
- `country`
- `role`
- `university` (if study path)
- `matchScore`
- `tag`
- `summary`
- `financials`
- `lifestyle`
- `alternatives`
- `futurePath`

## 11. Health and readiness
Health endpoint `GET /health` reports whether:
- `model_decision` is loaded
- `model_career` is loaded
- `model_market` is loaded

## 12. Architecture summary
1. Frontend onboarding data → `ResultsPage` sends `formData` to `/pathways/predict`.
2. Backend router receives payload and validates it against `PredictRequest`.
3. `pathway_service.run_prediction()` calls `engine.predict_decision()`.
4. `predict_decision()` uses ML model + rule-based label inference.
5. `build_pathways()` uses ML outputs plus user preferences to create ranked recommendations.
6. Backend returns the pathway list to the frontend.

## 13. Where to inspect code
- Router: `backend/app/routers/pathways.py`
- Service: `backend/app/services/pathway_service.py`
- ML engine: `backend/app/ml/engine.py`
- Schema: `backend/app/schemas/pathway.py`
- Frontend payload source: `frontend/src/context/AppContext.jsx`
- Frontend request call: `frontend/src/pages/ResultsPage.jsx`
