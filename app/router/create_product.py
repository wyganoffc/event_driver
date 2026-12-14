from fastapi import APIRouter, Depends, Cookie, HTTPException
from app.repository.schemas import ProductSchema, RefreshSchema
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from app.service.reglog import create_acceess_token, create_refresh_token, verify_token, require_role
from app.repository.actions import new_refresh, get_token, new_product

security = HTTPBearer()
cprouter = APIRouter()

@cprouter.post("/salesman/create_product", status_code=201)
async def create_product(product: ProductSchema,
                         creds: HTTPAuthorizationCredentials | None = Depends(security),
                         refresh_token: str | None = Cookie(default=None),
                         data: RefreshSchema | None = None):
    if verify_token(creds):
        if refresh_token:
            salesman = await get_token(refresh_token)
            if require_role("salesman", login=salesman.get("login")):
                res = await new_product(product)
                return res
        if data:
            salesman = await get_token(data.refresh_token)
            if require_role("salesman", login=salesman.get("login")):
                res = await new_product(product)
                return res
    access = create_acceess_token()
    if refresh_token:
        salesman = await get_token(refresh_token)
        if require_role("salesman", login=salesman.get("login")):
            res = await new_product(product)
            return {"new_access": access, "result": res}
    if data:
        salesman = await get_token(data.refresh_token)
        if require_role("salesman", login=salesman.get("login")):
            res = await new_product(product)
            return {"new_access": access, "result": res}
    res = False
    return {"new_access": access, "result": res}