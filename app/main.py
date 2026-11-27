from fastapi import FastAPI

app = FastAPI(title="Sensor Telemetry API")

@app.get("/health")
def health():
    return {"status":"ok"}