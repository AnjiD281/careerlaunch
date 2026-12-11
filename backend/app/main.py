from fastapi import FastAPI

app = FastAPI(
    title = "CareerLaunch API",
    description = "Backend API for CareerLaunch career management platform",
    version = "1.0.0"
)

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