from app.repository.database import engine, async_session
from app.repository.models import Base, UsersModel
from sqlalchemy import select

async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

async def new_user(data: dict) -> bool:
    async with async_session() as session:
        async with session.begin():
            try:
                user = UsersModel(
                    access = data["access"],
                    refresh = data["refresh"],
                    login = data["refresh"],
                    password = data["password"],
                    role = data["role"],
                    email = data["email"]
                )
                session.add(user)
                return True
            except:
                return False

async def get_user(login: str) -> dict | None:
    async with async_session() as session:
        async with session.begin():
            try:
                stmt = select(UsersModel.access,
                              UsersModel.refresh,
                              UsersModel.password,
                              UsersModel.role,
                              UsersModel.email).where(UsersModel.login == login)
                res = await session.execute(stmt)
                data = list(res.scalars().all())
                result = {"access": data[0],
                          "refresh": data[1],
                          "password": data[2],
                          "role": data[3],
                          "email": data[4]
                          }
                return result
            except:
                return None

async def insert_tokens(login: str, access: str, refresh: str) -> bool:
    async with async_session() as session:
        async with session.begin():
            try:
                stmt = select(UsersModel).where(UsersModel.login == login)
                result = await session.execute(stmt)
                user = result.scalar_one_or_none()
                user.refresh = refresh
                user.access = access
                await user.commit()
                return True
            except:
                return False

async def get_login(login: str) -> bool:
    async with async_session() as session:
        async with session.begin():
            try:
                stmt = select(UsersModel.login).where(UsersModel.login == login)
                result = await session.execute(stmt)
                user = result.scalar_one_or_none()
                return False if user is None else True
            except:
                return False
