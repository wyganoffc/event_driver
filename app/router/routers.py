from fastapi import FastAPI
from fastapi.responses import Response
from app.repository.schemas import LoginSchema, AuthSchema

app = FastAPI(
    title="event_driven",
    description="подъем скелета",
    version="0.1.0"
)

@app.get("/health", status_code=200)
async def get_health():
    return Response(status_code=200)

@app.post("/auth/register", status_code=201)
async def post_register(data: AuthSchema):
    ...

@app.get("/auth/login", status_code=200)
async def get_login(data: LoginSchema):
    ...