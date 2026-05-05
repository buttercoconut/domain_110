from sqlalchemy.orm import Session
from ..database.models import PickupRequestDB
from ..models.pickup_request import PickupRequestCreate, PickupRequest


def create_pickup_request(db: Session, request: PickupRequestCreate) -> PickupRequest:
    db_request = PickupRequestDB(**request.dict())
    db.add(db_request)
    db.commit()
    db.refresh(db_request)
    return PickupRequest.from_orm(db_request)
