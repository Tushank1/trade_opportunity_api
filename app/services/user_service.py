from fastapi import HTTPException, status, Request
from app.schemas import UserCreate, TokenResponse
from app.core.logger import logger
from app.middleware.rate_limit import check_rate_limit
from app.storage.memory_store import users_db
from app.core import hashing_manager, jwt_handler
import uuid
from datetime import datetime

class UserService:
    async def user_data(self, request: Request, body: UserCreate):
        try:
            check_rate_limit(f"register:{request.client.host}")
            if body.username in users_db:
                raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Username already exists")
            users_db[body.username] = {
                "hashed_password": hashing_manager.get_password_hash(body.password),
                "user_id": str(uuid.uuid4()),
                "created_at": datetime.utcnow().isoformat(),
            }
            token = jwt_handler.create_access_token({"sub": body.username})
            logger.info("New user registered: %s", body.username)
            return TokenResponse(access_token=token)
        except HTTPException:
            raise
        except Exception as e:
            logger.error(f"Error: {str(e)}")
            raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Error at the time of user register")
            
user_service = UserService()