from .auth import router as auth_router
from .users import router as users_router
from .pathways import router as pathways_router
from .jobs import router as jobs_router

__all__ = ["auth_router", "users_router", "pathways_router", "jobs_router"]
