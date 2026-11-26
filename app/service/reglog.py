import jwt
from datetime import datetime, timedelta, timezone
import uuid
import os
from dotenv import load_dotenv
from pwdlib import PasswordHash

load_dotenv()
SECRET_KEY = os.getenv("JWT_SECRET_KEY")
if not SECRET_KEY:
    raise RuntimeError("JWT_SECRET_KEY не задан в переменных окружения")
ALGORITHM = "HS256"


def create_acceess_token(user_id: int, email: str) -> str:
    payload = {
        "sub": str(user_id),
        "exp": datetime.now(timezone.utc) + timedelta(minutes=5),
        "iat": datetime.now(timezone.utc),
        "type": "access",
        "email": email
    }
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

def create_refresh_token(user_id: int, email: str) -> str:
    payload = {
        "sub": str(user_id),
        "exp": datetime.now(timezone.utc) + timedelta(days=1),
        "iat": datetime.now(timezone.utc),
        "type": "refresh",
        "email": email
    }
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

def verify_token(token: str) -> dict | None:
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    except jwt.ExpiredSignatureError:
        print("Токен протух")
    except jwt.InvalidTokenError:
        print("Токен невалидный")
    return None

def create_hash(password):
    password_hash = PasswordHash.recommended()
    return password_hash.hash(password)