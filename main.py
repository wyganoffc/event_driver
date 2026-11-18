from fastapi import FastAPI
from fastapi.responses import Response

app = FastAPI(
    title="event_driven",
    description="подъем скелета",
    version="0.1.0"
)

@app.get("/health")
async def get_health():
    return Response(status_code=200)