# app/main.py
from fastapi import FastAPI, HTTPException
from app.data import MODULE_3_QUALITY

app = FastAPI(
    title="Module 3 Quality API",
    version="1.0.0",
    description="Exposes Module 3 (Quality) CTD structure as strict JSON"
)

@app.get("/submission/module/{id}")
def get_module(id: str):
    if id == "3":
        return MODULE_3_QUALITY
    # agar sirf module 3 hi chahiye assessment mein, baaki ke liye 404 de
    raise HTTPException(status_code=404, detail="Module not supported")
