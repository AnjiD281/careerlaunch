from fastapi import FastAPI, status

# Import models so SQLAlchemy registers all tables
from app.models.job_application import JobApplication
from app.models.user import User
from app.routers import auth

from app.routers.application import router as application_router
from app.routers.general import router as genereal_router
app = FastAPI(
    title = "CareerLaunch API",
    description = "Backend API for CareerLaunch career management platform",
    version = "1.0.0"
)

app.include_router(genereal_router)
app.include_router(application_router)
app.include_router(auth.router)

