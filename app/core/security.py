from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi import HTTPException, status, Depends
from typing import Annotated
from app.core.jwt_handler import jwt_handler
from app.storage.memory_store import users_db

security = HTTPBearer()


async def get_current_user(
    credentials: Annotated[HTTPAuthorizationCredentials, Depends(security)]
    ):
    """Get current authenticated user from frontend using Bearer token."""
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    if not credentials:
        raise credentials_exception
    
    token_data = jwt_handler.verify_token(credentials.credentials, "access")
    if not token_data:
        raise credentials_exception
    
    username = token_data.get("sub")
    if not username or username not in users_db:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found")
    
    return {"username": username, "token": token_data}

