from fastapi import FastAPI

from app.routers import readings

app = FastAPI(title="Sensor Telemetry API")

app.include_router(readings.router)

@app.get("/health")
def health():
    return {"status":"ok"}