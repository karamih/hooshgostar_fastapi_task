from pydantic import BaseModel, Field
from datetime import datetime


class ObservationCreate(BaseModel):
    code: str = Field(..., max_length=128)
    metric_value: float | None = None
    description: str | None = None
    metadata: dict | None = None
    is_valid: bool | None = True


class ObservationUpdate(BaseModel):
    code: str | None = None
    metric_value: float | None = None
    description: str | None = None
    metadata: dict | None = None
    is_valid: bool | None = None


class Observation(BaseModel):
    id: int
    code: str
    metric_value: float
    description: str | None
    metadata: str | None
    is_valid: bool
    created_at: datetime

    model_config = {"from_attributes": True}
