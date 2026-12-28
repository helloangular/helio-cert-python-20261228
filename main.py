"""Certification test service. No secret, no AWS call."""
from fastapi import FastAPI

app = FastAPI(title="cert-python")


@app.get("/")
def root():
    return {"service": "cert-python", "ok": True}


@app.get("/health")
def health():
    return {"status": "healthy"}
