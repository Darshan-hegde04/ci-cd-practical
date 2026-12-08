from fastapi import FastAPI

app = FastAPI(title="CI/CD Practical API")


@app.get("/")
def home():
    return {
        "message": "Hello from CI/CD!",
        "status": "running"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}
