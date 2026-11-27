from datetime import datetime

from fastapi import APIRouter, HTTPException, status

from app.schemas import ReadingCreate, Reading


router = APIRouter(prefix="/readings", tags=["readings"])

readings : list[Reading] = []

@router.post("", response_model=Reading, status_code= status.HTTP_201_CREATED)
def create_reading(body: ReadingCreate):
    reading = Reading(
        id = len(readings) + 1,
        created_at = datetime.now(),
        **body.model_dump(),
    )
    readings.append(reading)
    return reading;