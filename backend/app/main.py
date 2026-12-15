from fastapi import FastAPI, status
from pydantic import BaseModel

app = FastAPI(
    title = "CareerLaunch API",
    description = "Backend API for CareerLaunch career management platform",
    version = "1.0.0"
)


class Application(BaseModel):
    company : str
    role : str
    status : str
    is_remote : bool


@app.get("/")
def home():
    return{
        "message" : "Welcome to careerLaunch API",
        "status" : "running"
    }

@app.get("/health")
def health_check():
    return{
        "status" : "healthy",
        "application" : "CareerLaunch"
    }

@app.post("/applications", status_code=status.HTTP_201_CREATED)
def create_applications(application:Application):
    return{
        "message" : "Application received successfully",
        "application" : application
    }