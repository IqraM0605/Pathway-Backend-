# GlobalPathways — FastAPI Backend

## Project Structure
```
backend/
├── app/
│   ├── main.py              ← FastAPI app entry point
│   ├── core/
│   │   ├── config.py        ← Settings (reads from .env)
│   │   ├── database.py      ← PostgreSQL + SQLAlchemy
│   │   └── security.py      ← JWT + Argon2 + auth dependencies ✅
│   ├── models/              ← SQLAlchemy ORM models
│   ├── schemas/             ← Pydantic request/response schemas
│   ├── routers/             ← FastAPI route handlers
│   ├── services/            ← Business logic layer
│   └── ml/
│       ├── engine.py        ← ML prediction engine (ported from Flask)
│       └── models/          ← .pkl model files
├── requirements.txt         ← Includes argon2-cffi for secure password hashing
├── .env.example
├── run.py
└── README.md
```

## 🔐 Security Features

✅ **Argon2id Password Hashing** — OWASP-recommended, memory-hard algorithm
✅ **JWT Authentication** — Secure token-based authentication
✅ **SQL Injection Protection** — SQLAlchemy ORM prevents SQL injection
✅ **CORS Protection** — Configured for localhost development

## Setup

### 1. Create PostgreSQL database
```sql
CREATE DATABASE globalpathways;
```

### 2. Configure environment
```bash
cp .env.example .env
# Edit .env with your DATABASE_URL, SECRET_KEY, and Google OAuth credentials
```
For local laptop runs, keep `FRONTEND_URL=http://localhost:5173` and `DATABASE_URL` pointed at your local PostgreSQL database.
For hosted runs, set `FRONTEND_URL`, `DATABASE_URL`, `GOOGLE_REDIRECT_URI`, and `BACKEND_CORS_ORIGINS` in your hosting provider environment.

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the server
```bash
python run.py
# OR
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

Server runs at: http://localhost:8000  
Swagger docs:   http://localhost:8000/docs

---

## API Reference

### Auth
| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| POST | `/auth/signup` | No | Register new user |
| POST | `/auth/login` | No | Login → JWT token |
| POST | `/auth/logout` | No | Logout (client drops token) |
| GET | `/auth/google` | No | Redirect to Google OAuth |
| GET | `/auth/google/callback` | No | Google OAuth callback |

### Users
| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| GET | `/users/me` | Yes | Get full profile |
| PUT | `/users/me` | Yes | Update profile |
| GET | `/users/me/stats` | Yes | Dashboard stats |

### Pathways
| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| POST | `/pathways/predict` | Optional | Run ML prediction |
| GET | `/pathways/saved` | Yes | List saved pathways |
| POST | `/pathways/save` | Yes | Save a pathway |
| DELETE | `/pathways/saved/{id}` | Yes | Delete saved pathway |

### Jobs
| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| GET | `/jobs` | No | List all jobs |
| POST | `/jobs` | Yes | Post a job (employer) |
| PUT | `/jobs/{id}` | Yes | Update own job |
| DELETE | `/jobs/{id}` | Yes | Delete own job |

---

## Google OAuth Setup
1. Go to https://console.cloud.google.com/apis/credentials
2. Create an OAuth 2.0 Client ID (Web application)
3. Add authorised redirect URI: `http://localhost:8000/auth/google/callback`
4. Copy Client ID and Secret into `.env`

## Notes
- `/pathways/predict` uses **optional auth** — existing frontend calls without a token still work
- JWT tokens expire after 7 days (configurable via `ACCESS_TOKEN_EXPIRE_MINUTES`)
- ML `.pkl` model files live in `app/ml/models/`
