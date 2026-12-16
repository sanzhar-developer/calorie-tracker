from sqlalchemy import select
from typing import Annotated
from fastapi.security import OAuth2PasswordBearer
from python_projects.schemas import UserCreate, UserRead, UserLogin, Token
from python_projects.models import User
from fastapi import Depends, FastAPI, HTTPException
from python_projects.database import get_db
from python_projects.auth import create_access_token, get_current_user
from pwdlib import PasswordHash


app = FastAPI()
passhash = PasswordHash.recommended()

db = Annotated[str, Depends()]

@app.post("/register", response_model=UserRead,status_code=201)
def register_user(user: UserCreate, db = Depends(get_db)):
    if user.username.strip() == "":
        raise HTTPException(status_code=400, detail="Имя пользователя не может быть пустым")
    if user.password.strip() == "":
        raise HTTPException(status_code=400, detail="Пароль не может быть пустым")
    if db.scalar(select(User).where(User.username == user.username)):
        raise HTTPException(status_code=409, detail="Имя пользователя уже занято")
    if db.scalar(select(User).where(User.email == user.email)):
        raise HTTPException(status_code=409, detail="Email уже зарегистрирован")
    password_hash = passhash.hash(user.password)
    new_user = User(username=user.username, email=user.email, password=password_hash)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user
@app.post("/login", response_model=Token)
def login_user(user: UserLogin, db = Depends(get_db)):
    dbuser = db.scalar(select(User).where(User.email == user.email))
    if dbuser is None or not passhash.verify(user.password, dbuser.password):
        raise HTTPException(status_code=401, detail="Неверная почта или пароль")
    return Token(access_token=create_access_token(dbuser.id))
@app.get("/profile", response_model=UserRead)
def get_profile(user = Depends(get_current_user)):
    return user
# @app.post("/habits/", status_code=201)
# def create_habit(habit: HabitCreate):
#     if habit.name.strip() == "":
#         raise HTTPException(status_code=400, detail="Название привычки не может быть пустым")
#     elif habit.duration <= 0:
#         raise HTTPException(status_code=400, detail="Продолжительность привычки должна быть больше нуля")
#     else:
#         habit_id = uuid.uuid4()
#         habit.id = habit_id
#         habits.append({
#             "id": str(habit_id),
#             "name": habit.name,
#             "duration": habit.duration,
#             "completed": habit.completed
#         })
#         return {"message": "Привычка успешно создана"}
    
# @app.get("/habits/")
# def get_habits():
#     return habits

# @app.put("/habits/{habit_id}/completions/{day}")
# def complete_habit(habit_id: str, day: date):
#     for h in habits:
#         if h["id"] == habit_id:
#             if "completions" not in h:
#                 h["completions"] = []
#             if day in h["completions"]:
#                 return {"id": habit_id, "day": day, "message": "Привычка уже выполнена в этот день"}
#             h["completions"].append(day)
#             return {"id": habit_id, "day": day, "message": "Привычка успешно выполнена"}
#     raise HTTPException(status_code=404, detail="Привычка не найдена")

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.get("/health")
def read_path():
    return {"status": "ok"}
