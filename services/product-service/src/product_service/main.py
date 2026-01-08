from fastapi import FastAPI

app = FastAPI(title="product-service", version="1.0.0")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/ready")
def ready():
    return {"ready": True}


@app.get("/products")
def list_products():
    return [
        {"id": 1, "name": "Keyboard"},
        {"id": 2, "name": "Mouse"},
    ]
