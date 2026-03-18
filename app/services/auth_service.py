from fastapi import HTTPException, status, Request
from app.schemas import UserLogin, TokenResponse
from app.core.logger import logger
from app.middleware.rate_limit import check_rate_limit
from app.storage.memory_store import users_db
from app.core import hashing_manager, jwt_handler

class AuthService:
    async def login_data(self, request: Request, body: UserLogin):
        try:
            check_rate_limit(f"login:{request.client.host}")
            user = users_db.get(body.username.lower())
            if not user or not hashing_manager.verify_password(body.password, user["hashed_password"]):
                raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
            access_token = jwt_handler.create_access_token({"sub": body.username.lower()})
            logger.info("User logged in: %s", body.username)
            return TokenResponse(access_token=access_token)
        except HTTPException:
            raise
        except Exception as e:
            logger.error(f"Error: {str(e)}")
            raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Error at the time of login")
            
auth_service = AuthService()