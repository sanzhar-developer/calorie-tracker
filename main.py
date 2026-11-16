from sqlite3 import Date

from fastapi import FastAPI, HTTPException
import uuid
from datetime import date

from pydantic import BaseModel, Field

class Habit(BaseModel):
    id: str | None = None
    name: str = Field(..., example="Чтение")
    duration: int = Field(..., example=30)
    completed: bool = False
habits = []
app = FastAPI()

@app.post("/habits/", status_code=201)
def create_habit(habit: Habit):
    if habit.name.strip() == "":
        raise HTTPException(status_code=400, detail="Название привычки не может быть пустым")
    elif habit.duration <= 0:
        raise HTTPException(status_code=400, detail="Продолжительность привычки должна быть больше нуля")
    else:
        habit_id = uuid.uuid4()
        habit.id = habit_id
        habits.append({
            "id": str(habit_id),
            "name": habit.name,
            "duration": habit.duration,
            "completed": habit.completed
        })
        return {"message": "Привычка успешно создана"}
    
@app.get("/habits/")
def get_habits():
    return habits

@app.put("/habits/{habit_id}/completions/{day}")
def complete_habit(habit_id: str, day: date):
    for h in habits:
        if h["id"] == habit_id:
            if "completions" not in h:
                h["completions"] = []
            if day in h["completions"]:
                return {"id": habit_id, "day": day, "message": "Привычка уже выполнена в этот день"}
            h["completions"].append(day)
            return {"id": habit_id, "day": day, "message": "Привычка успешно выполнена"}
    raise HTTPException(status_code=404, detail="Привычка не найдена")

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.get("/health")
def read_path():
    return {"status": "ok"}

list = [{"item_id": "Foo", "q": "blabla"}, {"item_id": "Bar", "q": "blabla1"}]
@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": list[item_id]["item_id"], "q": list[item_id]["q"]}