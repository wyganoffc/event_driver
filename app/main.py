from fastapi import FastAPI
from app.router.authorisation import aurouter
from fastapi.responses import Response

app = FastAPI(
    title="event_driven",
    description="регистрация и логин",
    version="0.3.0"
)

@app.get("/health", status_code=200)
async def get_health():
    return Response(status_code=200)

app.include_router(aurouter)