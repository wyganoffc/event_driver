from fastapi import APIRouter, Depends, Cookie
from fastapi.responses import Response
from app.repository.schemas import LoginSchema, AuthSchema, RefreshSchema
from app.service.register import register
from app.service.login import login
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from app.service.reglog import create_acceess_token, create_refresh_token, verify_token
from app.repository.actions import new_refresh, get_token

security = HTTPBearer()
router = APIRouter()

@router.post("/auth/register", status_code=201)
async def post_register(data: AuthSchema):
    await register(data)
    access = create_acceess_token()
    refresh = create_refresh_token()
    Response.set_cookie(key="refresh_token", value=refresh, httponly=True)
    await new_refresh(refresh=refresh)
    return {"access_token": access}

@router.get("/auth/login", status_code=200)
async def get_login(creds: HTTPAuthorizationCredentials = Depends(security), refresh_token: str | None = Cookie(default=None), data: RefreshSchema | None = None):
    if verify_token(creds):
        try:
            dat = await get_token(refresh_token)
            res = await login(dat)
            refresh = create_refresh_token()
            Response.set_cookie(key="refresh_token", value=refresh, httponly=True)
            await new_refresh(refresh=refresh)
            return res
        except:
            dat = await get_token(data.refresh_token)
            res = await login(dat)
            refresh = create_refresh_token()
            Response.set_cookie(key="refresh_token", value=refresh, httponly=True)
            await new_refresh(refresh=refresh)
            return res
    access = create_acceess_token()
    dat = await get_token(data.refresh_token)
    res = await login(dat)
    refresh = create_refresh_token()
    Response.set_cookie(key="refresh_token", value=refresh, httponly=True)
    await new_refresh(refresh=refresh)
    return {"new_access": access, "result": res}

@router.post("/refresh", status_code=201)
def post_refresh(creds: HTTPAuthorizationCredentials = Depends(security)):
    ...