import os
import uuid
from datetime import datetime, timedelta, timezone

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
