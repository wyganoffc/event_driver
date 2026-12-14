from fastapi import APIRouter, Depends, Cookie, HTTPException
from fastapi.responses import Response
from app.repository.schemas import LoginSchema, AuthSchema, RefreshSchema
from app.service.register import register
from app.service.login import login
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from app.service.reglog import create_acceess_token, create_refresh_token, verify_token
from app.repository.actions import new_refresh, get_token

security = HTTPBearer()
aurouter = APIRouter()

@aurouter.post("/auth/register", status_code=201)
async def post_register(data: AuthSchema):
    await register(data)
    access = create_acceess_token()
    refresh = create_refresh_token()
    Response.set_cookie(key="refresh_token", value=refresh, httponly=True)
    await new_refresh(refresh=refresh)
    # рефакторить ответы надо на Responce
    return {"access_token": access, "status_code": 201}

@aurouter.get("/auth/login", status_code=200)
async def get_login(creds: HTTPAuthorizationCredentials | None = Depends(security), refresh_token: str | None = Cookie(default=None), data: RefreshSchema | None = None):
    if verify_token(creds):
        if refresh_token:
            dat = await get_token(refresh_token)
            user = LoginSchema(
                login = dat.get("login"),
                password = dat.get("password")
            )
            res = await login(user)
            return res
        if data:
            dat = await get_token(data.refresh_token)
            user = LoginSchema(
                login=dat.get("login"),
                password=dat.get("password")
            )
            res = await login(user)
            return res
    access = create_acceess_token()
    if refresh_token:
        dat = await get_token(refresh_token)
        user = LoginSchema(
            login=dat.get("login"),
            password=dat.get("password")
        )
        res = await login(user)
        return {"new_access": access, "result": res}
    if data:
        dat = await get_token(data.refresh_token)
        user = LoginSchema(
            login=dat.get("login"),
            password=dat.get("password")
        )
        res = await login(user)
        return {"new_access": access, "result": res}
    res = False
    return {"new_access": access, "result": res}

@aurouter.post("/refresh", status_code=201)
async def post_refresh(creds: HTTPAuthorizationCredentials = Depends(security)):
    try:
        if verify_token(creds):
            refresh = create_refresh_token()
            Response.set_cookie(key="refresh_token", value=refresh, httponly=True)
            await new_refresh(refresh=refresh)
            return {"status_code": 201, "description": "рефреш обновлён"}
        access = create_acceess_token()
        refresh = create_refresh_token()
        Response.set_cookie(key="refresh_token", value=refresh, httponly=True)
        await new_refresh(refresh=refresh)
        return {"new_access": access, "status_code": 201, "description": "рефреш обновлён"}
    except:
        raise HTTPException(
            status_code=500,
            detail={"error": "server_error", "message": "Ошибка на стороне сервера"},
            headers={"X-Error-Code": "SERVER_ERROR"},
        )