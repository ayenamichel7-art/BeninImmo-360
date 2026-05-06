from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from .. import models, schemas, database
import json
import subprocess

router = APIRouter()

get_db = database.get_db

@router.get("/price-suggestion/{property_id}", response_model=dict)
def price_suggestion(property_id: int, db: Session = Depends(get_db)):
    # Pull property details
    prop = db.query(models.Property).filter(models.Property.id == property_id).first()
    if not prop:
        raise HTTPException(status_code=404, detail="Property not found")
    # Call local Ollama model (assumes Ollama server running and model named immo-expert)
    prompt = f"Analyse le bien suivant et suggère un loyer mensuel optimal pour Cotonou.\nTitre: {prop.title}\nDescription: {prop.description or ''}\nSurface: {prop.price} USD (prix de vente ou base)\nLocalisation: {prop.address}\n"
    try:
        result = subprocess.run([
            "ollama", "run", "immo-expert", "--prompt", prompt
        ], capture_output=True, text=True, timeout=30)
        suggestion = result.stdout.strip()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    return {"suggested_rent": suggestion}
