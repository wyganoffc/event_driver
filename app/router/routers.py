from fastapi import FastAPI, HTTPException
from fastapi.responses import Response
from app.repository.schemas import LoginSchema, AuthSchema
from app.service.reglog import create_acceess_token, create_refresh_token, create_hash, verify_token
from app.repository.actions import get_login, new_user, get_user, insert_tokens

app = FastAPI(
    title="event_driven",
    description="регистрация и логин",
    version="0.2.0"
)

@app.get("/health", status_code=200)
async def get_health():
    return Response(status_code=200)

@app.post("/auth/register", status_code=201)
async def post_register(data: AuthSchema):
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

@app.get("/auth/login", status_code=200)
async def get_login(data: LoginSchema):
    if not get_login(data.login):
        raise HTTPException(
            status_code=400,
            detail={"error": "incorrect_login", "message": "Пользователя с таким логином не существует"},
            headers={"X-Error-Code": "INCORRECT_LOGIN"},
        )
    user = await get_user(data.login)
    password_hash = await create_hash(data.password)
    if password_hash != user["password"]:
        raise HTTPException(
            status_code=400,
            detail={"error": "incorrect_password", "message": "Пароль неверный"},
            headers={"X-Error-Code": "INCORRECT_PASSWORD"},
        )

    access = create_acceess_token(user["email"])
    refresh = create_refresh_token(user["email"])
    result = await insert_tokens(data.login, access, refresh)
    if not result:
        raise HTTPException(
            status_code=500,
            detail={"error": "server_error", "message": "Ошибка на стороне сервера"},
            headers={"X-Error-Code": "SERVER_ERROR"},
        )
    return Response(
            content="Успешный логин",
            status_code=200,
            headers={"X-Custom": "correct_login"},
        )
