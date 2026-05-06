from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from .. import models, schemas, database

router = APIRouter()

get_db = database.get_db

@router.post("/simulate", status_code=status.HTTP_200_OK)
def simulate_payment(property_id: int, amount: float, db: Session = Depends(get_db)):
    # Dummy implementation – just echo back
    return {"status": "simulated", "property_id": property_id, "amount": amount}
