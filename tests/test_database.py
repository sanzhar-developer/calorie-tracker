from sqlalchemy import text
from python_projects.database import engine

def test_database_connection():
    with engine.connect() as conn:
        assert conn.execute(text("SELECT 1")).scalar() == 1, "Database connection should return 1 for SELECT 1"