import uuid
import os
import dotenv
from sqlalchemy.orm import DeclarativeBase, sessionmaker, Mapped, mapped_column
from sqlalchemy import  create_engine

dotenv.load_dotenv(override=True)
engine = create_engine(os.getenv("DATABASE_URL"))
Session = sessionmaker(bind=engine)
class Base(DeclarativeBase):
    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
def get_db():
    db = Session()
    try:
        yield db
    finally:
        db.close()