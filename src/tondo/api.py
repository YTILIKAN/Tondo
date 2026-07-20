"""API REST FastAPI pour Tondo."""

from fastapi import FastAPI

app = FastAPI(title="Tondo API", version="0.1.0")


@app.get("/")
async def root():
    return {"message": "Tondo API — Traducteur automatique pour langues africaines"}
