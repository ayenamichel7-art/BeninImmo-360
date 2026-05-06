from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from . import auth
from .. import models, schemas, database

router = APIRouter()

# Dependency
get_db = database.get_db

@router.get("/tenants/me/rentals", response_model=List[schemas.RentalRead])
def get_my_rentals(current_user: models.User = Depends(auth.get_current_user), db: Session = Depends(get_db)):
    rentals = db.query(models.Rental).filter(models.Rental.tenant_id == current_user.id).all()
    return rentals

@router.get("/owners/{owner_id}/properties", response_model=List[schemas.PropertyRead])
def get_owner_properties(owner_id: int, db: Session = Depends(get_db)):
    props = db.query(models.Property).filter(models.Property.owner_id == owner_id).all()
    return props

@router.post("/payments/simulate", status_code=status.HTTP_200_OK)
def simulate_payment(property_id: int, amount: float, db: Session = Depends(get_db)):
    # In a real app, you’d integrate with Mobile Money API.
    # Here we just return a success payload.
    return {"status": "success", "property_id": property_id, "amount": amount}
