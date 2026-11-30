from fastapi import APIRouter
from fastapi.responses import Response
from app.repository.schemas import LoginSchema, AuthSchema
from app.service.register import register
from app.service.login import login

router = APIRouter()

@router.get("/health", status_code=200)
async def get_health():
    return Response(status_code=200)

@router.post("/auth/register", status_code=201)
async def post_register(data: AuthSchema):
    res = await register(data)
    return res

@router.get("/auth/login", status_code=200)
async def get_login(data: LoginSchema):
    res = await login(data)
    return res
