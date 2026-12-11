import uuid
from sqlalchemy import Date, ForeignKey, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import date
from python_projects.database import Base

class User(Base):
    __tablename__ = "users"
    habits: Mapped[list["Habit"]] = relationship(back_populates="user", cascade="all, delete-orphan")
    username: Mapped[str] = mapped_column(nullable=False, unique=True)
    email: Mapped[str] = mapped_column(nullable=False, unique=True)
    password: Mapped[str]
    attempt_ai: Mapped[int] = mapped_column(default=0)
class Habit(Base):
    __tablename__ = "habits"
    user_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id"), nullable=False)
    name: Mapped[str] = mapped_column(nullable=False)
    description: Mapped[str | None] = mapped_column(nullable=True)
    start_date: Mapped[date] = mapped_column(nullable=False)
    end_date: Mapped[date | None] = mapped_column(Date, nullable=True)

    user: Mapped[User] = relationship(back_populates="habits")
    completions: Mapped[list["Completion"]] = relationship(back_populates="habit", cascade="all, delete-orphan") 
class Completion(Base):
    __tablename__ = "completion"
    __table_args__ = (UniqueConstraint("habit_id", "completion_date"),)
    habit_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("habits.id"), nullable=False)
    completion_date: Mapped[date]
    habit: Mapped[Habit] = relationship(back_populates="completions")