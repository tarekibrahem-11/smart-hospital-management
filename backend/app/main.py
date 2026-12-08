from fastapi import FastAPI

app = FastAPI(
    title="Smart Hospital Management System",
    description="Backend API for Smart Hospital",
    version="0.1.0",
)


@app.get("/")
def root():
    return {
        "message": "Welcome to Smart Hospital Management System",
        "status": "running",
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "smart-hospital-backend",
    }
