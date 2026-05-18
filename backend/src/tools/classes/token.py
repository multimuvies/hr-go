from fastapi import HTTPException, Depends
from datetime import datetime, timedelta
from jose import JWTError, jwt
from typing import Optional
from jose import jwt, JWTError
from fastapi.security import OAuth2PasswordBearer
from datetime import datetime, timedelta
from sqlalchemy.ext.asyncio import AsyncSession

from .hasher import Hasher
from ...db.engine import get_db
from...settings.config import Config
from ...db.interfaces.user import UserDAL

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login/")

class JWTToken:
    @staticmethod
    async def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
        to_encode = data.copy()
        expire = datetime.now() + (expires_delta or timedelta(seconds=Config.ACCESS_TOKEN_EXPIRE_MINUTES))
        to_encode.update({"exp": expire})
        encoded_jwt = jwt.encode(to_encode, Config.SECRET_KEY, algorithm=Config.ALGORITHM)
        return encoded_jwt
    
    @staticmethod
    async def create_refresh_token(data: dict, expires_delta: Optional[timedelta] = None):
        to_encode = data.copy()
        expire = datetime.now() + (expires_delta or timedelta(days=Config.REFRESH_TOKEN_EXPIRE_DAYS))
        to_encode.update({"exp": expire})
        encoded_jwt = jwt.encode(to_encode, Config.SECRET_KEY, algorithm=Config.ALGORITHM)
        return encoded_jwt
    
    @staticmethod
    async def _get_user_for_auth(identifier: str, session: AsyncSession):
        async with session.begin():
            user_dal = UserDAL(session)
            
            if "@" in identifier:
                return await user_dal.get_user_by_email(email=identifier)
            else:
                return await user_dal.get_user_by_username(username=identifier)
        
    @staticmethod
    async def decode_access_token(token: str) -> Optional[str]:
        try:
            payload = jwt.decode(token, Config.SECRET_KEY, algorithms=[Config.ALGORITHM])
            sub: str = payload.get("sub")
            if sub is None:
                raise HTTPException(status_code=401, detail="Invalid authentication credentials")
            return sub
        except JWTError:
            raise HTTPException(status_code=401, detail="Invalid authentication credentials")
    
    @staticmethod
    async def decode_refresh_token(token: str) -> Optional[str]:
        try:
            payload = jwt.decode(token, Config.SECRET_KEY, algorithms=[Config.ALGORITHM])
            sub: str = payload.get("sub")
            if sub is None:
                raise HTTPException(status_code=401, detail="Invalid refresh token")
            return sub
        except JWTError:
            raise HTTPException(status_code=401, detail="Invalid refresh token")
        
    @staticmethod
    async def refresh_access_token(refresh_token: str, db: AsyncSession):
        identifier = await JWTToken.decode_refresh_token(refresh_token)
        user = await JWTToken._get_user_for_auth(identifier=identifier, session=db)
        if not user:
            raise HTTPException(status_code=401, detail="User not found")
        
        access_token = await JWTToken.create_access_token(data={"sub": user.email})
        return access_token
        
    @staticmethod
    async def authenticate_user(identifier: str, password: str, db: AsyncSession):
        user = await JWTToken._get_user_for_auth(identifier, db)
        if user is None: 
            return 
        if not Hasher.verify_password(password, user.password_hash): 
            return 
        return user

    @staticmethod
    async def get_current_user_from_token(
        token: str = Depends(oauth2_scheme),
        refresh_token: str = Depends(oauth2_scheme),
        db: AsyncSession = Depends(get_db)):
        try:
            identifier = await JWTToken.decode_access_token(token)
            user = await JWTToken._get_user_for_auth(identifier=identifier, session=db)
            if not user:
                raise HTTPException(status_code=401, detail="User not found")
            return user
        except HTTPException:
            # Если access токен истек - пытаемся обновить
            if refresh_token:
                tokens = await JWTToken.refresh_access_token(refresh_token, db)
                return {"detail": "Access token expired", "new_tokens": tokens}
            raise HTTPException(status_code=403, detail="Forbidden. Your session has expired")
