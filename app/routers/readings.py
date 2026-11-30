from sqlalchemy.orm import Session
from fastapi import APIRouter, HTTPException, status, Depends
from sqlalchemy import select, func

from app.db import get_db
from app.schemas import ReadingCreate, Reading, ReadingStats, ReadingUpdate
from app.models import ReadingModel



router = APIRouter(prefix="/readings", tags=["readings"])


@router.get("/stats", response_model=ReadingStats)
def get_stat(sensor_id: str, db: Session = Depends(get_db) ):
   stmt = select(
       func.count(ReadingModel.id),
       func.min(ReadingModel.value),
       func.max(ReadingModel.value),
       func.avg(ReadingModel.value)
       
   ).where(
       ReadingModel.sensor_id == sensor_id
   )
   if stmt is None:
       raise HTTPException(status_code=404, detail="reading not found")
   count, low, high, avg = db.execute(stmt).one()
   stat = ReadingStats(
       sensor_id=sensor_id,
       count=count,
       min=low,
       max=high,
       avg=avg
   )
   return stat


@router.post("", response_model=Reading, status_code= status.HTTP_201_CREATED)
def create_reading(body: ReadingCreate,db: Session = Depends(get_db)):
    reading = ReadingModel(
        sensor_id=body.sensor_id,
        value=body.value,
        unit=body.unit,
        machine_id=body.machine_id
    )
    db.add(reading)
    db.commit()
    db.refresh(reading)
    print("Session: ",db)
    return reading;

@router.get("", response_model=list[Reading])
def get_readings(sensor_id: str | None = None, limit: int = 50, offset: int = 0, db: Session = Depends(get_db)):
    stmt = select(ReadingModel)

    if sensor_id is not None:
        stmt = stmt.where(ReadingModel.sensor_id == sensor_id)

    stmt = stmt.order_by(ReadingModel.id).limit(limit)
    stmt = stmt.offset(offset)

    return db.scalars(stmt).all()

@router.get("/{reading_id}", response_model=Reading)
def get_reading(reading_id: int, db: Session = Depends(get_db)):
    reading = db.get(ReadingModel, reading_id)
    if reading is None:
        raise HTTPException(status_code=404, detail="Reading not found")
    return reading

@router.delete("/{reading_id}", status_code= status.HTTP_204_NO_CONTENT)
def delete_reading(reading_id: int, db: Session = Depends(get_db)):
    print(reading_id)
    reading = db.get(ReadingModel, reading_id)
    if reading is None:
        raise HTTPException(status_code=404, detail="reading not found")
    db.delete(reading)
    db.commit()

    

@router.put("/{reading_id}", response_model=Reading)
def update_reading(body: ReadingCreate,reading_id: int, db: Session = Depends(get_db)):
    reading = db.get(ReadingModel, reading_id)
    if reading is None:
        raise HTTPException(status_code=404, detail="reading not found")
    reading.sensor_id = body.sensor_id
    reading.value = body.value
    reading.unit = body.unit
    reading.machine_id=body.machine_id
    db.commit()
    return reading

@router.patch("/{reading_id}", response_model=Reading )
def patch_reading(body: ReadingUpdate, reading_id: int, db:Session = Depends(get_db)):
    reading = db.get(ReadingModel, reading_id)
    if reading is None:
        raise HTTPException(status_code=404, detail="reading not found")
    data = body.model_dump(exclude_unset=True,exclude_none=True)
    for key, value in data.items():
        setattr(reading, key, value)
    db.commit()
    return reading
    


    


        


