from fastapi import HTTPException
from fastapi.responses import Response
from app.repository.schemas import AuthSchema
from app.service.reglog import create_acceess_token, create_refresh_token, create_hash
from app.repository.actions import get_login, new_user

async def register(data: AuthSchema):
    if await get_login(data.login):
        raise HTTPException(
            status_code=401,
            detail={"error": "using_login", "message": "Логин занят"},
            headers={"X-Error-Code": "USING_LOGIN"},
        )
    if data.password1 != data.password2:
        raise HTTPException(
            status_code=400,
            detail={"error": "incorrect_password", "message": "Пароли не совпадают"},
            headers={"X-Error-Code": "INCORRECT_PASSWORD"},
        )

    access = create_acceess_token(data.email)
    refresh = create_refresh_token(data.email)
    hash_password = await create_hash(data.password1)

    datafdb = {
        "access": access,
        "refresh": refresh,
        "login": data.login,
        "password": hash_password,
        "role": "user",
        "email": data.email
    }

    result = await new_user(datafdb)
    if result:
        return Response(
            content="Создан пользователь",
            status_code=201,
            headers={"X-Custom": "create_user"},
        )
    raise HTTPException(
        status_code=500,
        detail={"error": "server_error", "message": "Ошибка на стороне сервера"},
        headers={"X-Error-Code": "SERVER_ERROR"},
    )