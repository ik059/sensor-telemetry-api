from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field

class ReadingCreate(BaseModel):
    sensor_id: str = Field(min_length=1, max_length=50)
    value: float
    unit: Literal["bar", "°C", "rpm"] = "bar"

class Reading(ReadingCreate):
    id: int
    created_at: datetime

class ReadingStats(BaseModel):
    sensor_id: str
    count: int
    min: float
    max: float
    avg: float