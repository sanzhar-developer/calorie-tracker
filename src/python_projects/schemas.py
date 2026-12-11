from pydantic import BaseModel, ConfigDict, Field, EmailStr
import uuid
class UserCreate(BaseModel):
    username: str = Field(...)
    email: EmailStr = Field(..., example="example@gmail.com")
    password: str = Field(..., min_length=8)
class UserRead(BaseModel):
    id: uuid.UUID
    username: str
    email: EmailStr
    model_config = ConfigDict(from_attributes=True)
class UserLogin(BaseModel):
    email: EmailStr
    password: str
class Token(BaseModel):
    access_token: str
    token_type:str = "bearer"        
class HabitCreate(BaseModel):
    id: str | None = None
    name: str = Field(..., example="Чтение")
    duration: int = Field(..., example=30)
    completed: bool = False