from fastapi import FastAPI
import os

app = FastAPI()


@app.get("/")
def read_root():
    return {
        "message": "FastAPI works in Kubernetes!",
        "db_name": os.getenv("DB_NAME"),
        "db_user": os.getenv("DB_USER"),
        "app_env": os.getenv("APP_ENV", "dev")
    }


@app.get("/health")
def health():
    return {"status": "ok"}