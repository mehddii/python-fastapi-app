from fastapi import FastAPI

from .config import settings

app = FastAPI(
    title=settings.APP_NAME,
    debug=settings.DEBUG
)


@app.get("/")
def root():
    return {"message": "Bonjour de Mahdi - version 2"}


@app.get("/health")
def health():
    return {"ok": True}


@app.get("/medicine")
def medicine():
    return {
        "medicines": [
            {"name": "Paracetamol", "use": "pain and fever"},
            {"name": "Ibuprofen", "use": "pain and inflammation"},
        ]
    }
