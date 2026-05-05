from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..database.database import SessionLocal
from ..models.pickup_request import PickupRequestCreate, PickupRequest
from ..services.pickup_service import create_pickup_request

router = APIRouter(prefix="/pickup", tags=["pickup"])

# Dependency

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/request", response_model=PickupRequest, status_code=status.HTTP_201_CREATED)
def request_pickup(request: PickupRequestCreate, db: Session = Depends(get_db)):
    return create_pickup_request(db, request)
