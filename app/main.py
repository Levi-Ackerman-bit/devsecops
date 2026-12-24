from fastapi import FastAPI

app = FastAPI(
    title="DevSecOps API",
    description="A practical application for learning DevSecOps",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to the DevSecOps API"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }