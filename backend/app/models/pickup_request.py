from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

class PickupRequestCreate(BaseModel):
    customer_id: int = Field(..., description="고객 ID")
    pickup_address: str = Field(..., description="픽업 주소")
    pickup_lat: float = Field(..., description="픽업 위도")
    pickup_lng: float = Field(..., description="픽업 경도")
    delivery_address: str = Field(..., description="배송 주소")
    delivery_lat: float = Field(..., description="배송 위도")
    delivery_lng: float = Field(..., description="배송 경도")
    scheduled_time: Optional[datetime] = Field(None, description="예약 픽업 시간")

class PickupRequest(PickupRequestCreate):
    id: int
    status: str = Field("PENDING", description="픽업 상태")
    created_at: datetime
    updated_at: datetime
