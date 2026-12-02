from fastapi import HTTPException
from fastapi.responses import Response
from app.repository.schemas import LoginSchema
from app.service.reglog import create_hash
from app.repository.actions import get_login, get_user

async def login(data: LoginSchema):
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
    return Response(
            content="Успешный логин",
            status_code=200,
            headers={"X-Custom": "correct_login"},
        )
