from fastapi import APIRouter, status
from app.schemas.application import Application

router = APIRouter()

@router.post("/applications", status_code=status.HTTP_201_CREATED)
def create_application(application:Application):
    return {
        "message" : "Application received Sucessfully",
        "application" : application
    }