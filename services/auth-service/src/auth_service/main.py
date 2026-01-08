from fastapi import FastAPI

app = FastAPI(title="auth-service", version="1.0.0")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/ready")
def ready():
    return {"ready": True}


@app.post("/login")
def login():
    return {"token": "fake-jwt-token"}
