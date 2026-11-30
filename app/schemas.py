from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

class ReadingCreate(BaseModel):
    sensor_id: str = Field(min_length=1, max_length=50)
    value: float
    unit: Literal["bar", "°C", "rpm"] = "bar"
    machine_id: str = Field(min_length=4, max_length=5)

class Reading(ReadingCreate):
    model_config=ConfigDict(from_attributes=True)
    id: int
    created_at: datetime

class ReadingStats(BaseModel):
    sensor_id: str
    count: int
    min: float
    max: float
    avg: float

class ReadingUpdate(BaseModel):
    sensor_id: str | None = Field(default=None, min_length=1, max_length=50)
    value: float | None = None
    unit: Literal["bar", "°C", "rpm"] | None = None
    machine_id: str | None =  Field(default=None, min_length=4, max_length=5)
