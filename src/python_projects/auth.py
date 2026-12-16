import os
import uuid
from datetime import datetime, timedelta, timezone
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi import Depends, HTTPException, status
from sqlalchemy import select
from python_projects.database import get_db
from python_projects.models import User
import dotenv
import jwt

dotenv.load_dotenv(override=True)
SECRET_KEY = os.environ["SECRET_KEY"]
ALGORITHM = "HS256"
def create_access_token(user_id: uuid.UUID) -> str:
    payload = {
        "sub": str(user_id),
        "exp": datetime.now(timezone.utc) + timedelta(days=3),
    }
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
bearer = HTTPBearer()
def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(bearer), db = Depends(get_db)):
    token = credentials.credentials
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=ALGORITHM, options={"require": ["exp", "sub"]})
        subject = payload.get("sub")
        if not isinstance(subject, str):
            raise HTTPException(
                status_code=401,
                detail="Некорректный ID в токене",
                headers={"WWW-Authenticate": "Bearer"},
            )
        user_id = uuid.UUID(subject)
        user = db.scalar(select(User).where(User.id == user_id))
        if user is None:
            raise HTTPException(status_code=401, detail="Пользователь с таким ID не найден", headers={"WWW-Authenticate": "bearer"})
        return user
    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Длительность токена исчерпана",
            headers={"WWW-Authenticate": "bearer"}
        )
    except jwt.InvalidTokenError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Введен неверный токен",
            headers={"WWW-Authenticate": "bearer"}            
        )
    except ValueError:
        raise HTTPException(
            status_code=401,
            detail="Некорректный ID в токене",
            headers={"WWW-Authenticate": "Bearer"},   
        )

