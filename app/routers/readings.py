from datetime import datetime

from fastapi import APIRouter, HTTPException, status

from app.schemas import ReadingCreate, Reading, ReadingStats


router = APIRouter(prefix="/readings", tags=["readings"])

readings : list[Reading] = []

@router.get("/stats", response_model=ReadingStats)
def get_stat(sensor_id: str ):
   values = [r.value for r in readings if r.sensor_id == sensor_id]

   if not values:
       raise HTTPException(status_code= 404, detail="No reading found for this sensor")

   return ReadingStats(
       sensor_id=sensor_id,
       count=len(values),
       min=min(values),
       max=max(values),
       avg=round(sum(values)/len(values),2)
   )

@router.post("", response_model=Reading, status_code= status.HTTP_201_CREATED)
def create_reading(body: ReadingCreate):
    reading = Reading(
        id = len(readings) + 1,
        created_at = datetime.now(),
        **body.model_dump(),
    )
    readings.append(reading)
    return reading;

@router.get("", response_model=list[Reading])
def get_readings(sensor_id: str | None = None, limit: int = 50):
    result: list[Reading] = []
    if sensor_id is None:
        result = readings
    else:   
        for r in readings:
            if r.sensor_id == sensor_id:
                result.append(r)
    return result[:limit]

@router.get("/{reading_id}", response_model=Reading)
def get_reading(reading_id: int):
    for r in readings:
        if r.id == reading_id:
            return r
    raise HTTPException(status_code=404, detail="Reading not found")

@router.delete("/{reading_id}", status_code= status.HTTP_204_NO_CONTENT)
def delete_reading(reading_id: int):
    for r in readings:
        if r.id == reading_id:
            readings.remove(r)
            return
    raise HTTPException(status_code=404, detail="reading not found")

@router.put("/{reading_id}", response_model=Reading)
def updated_reading(body: ReadingCreate,reading_id: int):
    for i,r in enumerate(readings):
        if r.id == reading_id:
            readings[i] = Reading(id=r.id, created_at= r.created_at, **body.model_dump())

    raise HTTPException(status_code=404, detail="reading not found")


        


