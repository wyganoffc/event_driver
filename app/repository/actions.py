from app.repository.database import engine, async_session
from app.repository.models import Base, Users, Refresh
from sqlalchemy import select
import uuid, jwt
from app.service.reglog import verify_token

async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

async def new_user(data: dict) -> bool:
    async with async_session() as session:
        async with session.begin():
            try:
                user = Users(
                    # id = uuid.uuid4(),
                    login = data["login"],
                    password = data["password"],
                    role = data["role"],
                    email = data["email"]
                )
                session.add(user)
                session.flush()
                session.commit()
                return True
            except:
                return False

async def get_user(login: str) -> dict | None:
    async with async_session() as session:
        async with session.begin():
            try:
                stmt = select(Users.password,
                              Users.role,
                              Users.email,
                              Users.id).where(Users.login == login)
                res = await session.execute(stmt)
                data = list(res.scalars().all())
                result = {
                    "login": login,
                    "password": data[0],
                    "role": data[1],
                    "email": data[2],
                    "id": data[3]
                          }
                return result
            except:
                return None

async def get_login(login: str) -> bool:
    async with async_session() as session:
        async with session.begin():
            try:
                stmt = select(Users.login).where(Users.login == login)
                result = await session.execute(stmt)
                user = result.scalar_one_or_none()
                return False if user is None else True
            except:
                return False

async def new_refresh(refresh: str):
    async with async_session() as session:
        async with session.begin():
            try:
                refreshret = Refresh(refresh=refresh)
                session.add(refreshret)
                session.commit()
                return True
            except:
                return False

async def get_token(refresh: str):
    async with async_session() as session:
        async with session.begin():
            try:
                data = jwt.decode(refresh)
                if verify_token(data):
                    stmt = select(Users.login).where(Users.id == data.get("sub"))
                    result = await session.execute(stmt)
                    login = result.scalar_one_or_none()
                    ret = get_user(login)
                    return ret
            except:
                return None