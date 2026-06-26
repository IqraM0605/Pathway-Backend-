"""
GlobalPathways — FastAPI Backend
==================================
Startup: loads ML models, initialises PostgreSQL tables, mounts all routers.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import os

from .core.config import settings
from .core.database import init_db
from .routers import auth_router, users_router, pathways_router, jobs_router

app = FastAPI(
    title="GlobalPathways API",
    description="Career pathway prediction, auth, jobs, and user profiles.",
    version="2.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# ── CORS ──────────────────────────────────────────────────────────────────────
# Allow frontend origins (no trailing slashes). Add extra local origins with
# BACKEND_CORS_ORIGINS=http://192.168.1.10:5173,http://localhost:5174
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_origin_regex=r"https?://(localhost|127\.0\.0\.1)(:\d+)?",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Startup ───────────────────────────────────────────────────────────────────

@app.on_event("startup")
def on_startup():
    print("=" * 55)
    print("  GlobalPathways Career API  –  FastAPI  –  port 8000")
    print("=" * 55)

    init_db()
    print("[OK] PostgreSQL tables ready.")

    os.makedirs(settings.upload_dir, exist_ok=True)
    print(f"[OK] Upload dir ready: {settings.upload_dir}")

# Mount uploads for static file serving (dev mode resume downloads)
_upload_dir = os.path.abspath("./uploads")
os.makedirs(_upload_dir, exist_ok=True)
app.mount("/uploads", StaticFiles(directory=_upload_dir), name="uploads")


# ── Root / Health ─────────────────────────────────────────────────────────────

@app.get("/health", tags=["Health"])
def health():
    return {
        "status": "ok",
        "database": "postgresql"
    }



# ── Mount routers ─────────────────────────────────────────────────────────────

app.include_router(auth_router)
app.include_router(users_router)
app.include_router(pathways_router)
app.include_router(jobs_router)
