from fastapi import APIRouter, Depends, Cookie, HTTPException
from app.repository.schemas import ProductSchema, RefreshSchema
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from app.service.reglog import create_acceess_token, create_refresh_token, verify_token, require_role
from app.repository.actions import new_refresh, get_token, new_product, get_productes
from app.service.reglog import require_role

adrouter = APIRouter()
security = HTTPBearer()

@adrouter.get("/admin/get_all_product", status_code=200)
async def get_productes(creds: HTTPAuthorizationCredentials | None = Depends(security),
                        refresh_token: str | None = Cookie(default=None),
                        data: RefreshSchema | None = None):
    if verify_token(creds):
        if refresh_token:
            dat = await get_token(refresh_token)
            if require_role("admin", refresh=refresh_token, login=dat["login"]):
                return get_productes()
        if data:
            dat = await get_token(refresh_token)
            if require_role("admin", refresh=refresh_token, login=dat["login"]):
                return get_productes()
    # переделать: если рефреш не сдох
    access = create_acceess_token()
    if refresh_token:
        dat = await get_token(refresh_token)
        if require_role("admin", refresh=refresh_token, login=dat["login"]):
            return {"new_access": access, "result": get_productes()}
    if data:
        dat = await get_token(refresh_token)
        if require_role("admin", refresh=refresh_token, login=dat["login"]):
            return {"new_access": access, "result": get_productes()}
    return {"new_access": access, "result": False}