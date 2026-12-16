from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def home():
    return{
        "message" : "Welcome to Career Launch API",
        "status" : "running"
    }

@router.get("/healthy")
def health_check():
    return{
        "status" : "healthy",
        "application" : "Career Launch"
    }