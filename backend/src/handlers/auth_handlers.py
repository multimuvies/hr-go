
from datetime import timedelta
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException, Depends, APIRouter
from fastapi.security import OAuth2PasswordRequestForm

from ..db import get_db
from ..schemas.auth import Token
from ..settings.config import Config
from ..tools.classes.token import JWTToken

auth_router = APIRouter()

@auth_router.post("/login/", response_model=Token)
async def login_user(
    form_data: OAuth2PasswordRequestForm = Depends(), 
    db: AsyncSession = Depends(get_db)
) -> Token:
    # Аутентификация пользователя (проверка, что Вася228 это Вася228)
    user = await JWTToken.authenticate_user(form_data.username, form_data.password, db)
    if not user: 
        raise HTTPException(
            status_code=401, 
            detail="Incorrect username or password",
        )
    
    # Фабрика access и refresh токенов 
    access_token_expires = timedelta(minutes=Config.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = await JWTToken.create_access_token(
        data={"id": str(user.id), "sub": user.username, "email": user.email},
        expires_delta=access_token_expires
    )
    
    refresh_token_expires = timedelta(days=Config.REFRESH_TOKEN_EXPIRE_DAYS)
    refresh_token = await JWTToken.create_refresh_token(
        data={"id": str(user.id), "sub": user.username, "email": user.email},
        expires_delta=refresh_token_expires
    )
    
    return Token(access_token=access_token, refresh_token=refresh_token)

@auth_router.post("/token/refresh/", response_model=Token)
async def refresh_token(
    refresh_token: str,
    db: AsyncSession = Depends(get_db)
) -> Token:
    new_access_token = await JWTToken.refresh_access_token(refresh_token, db)
    return Token(access_token=new_access_token, refresh_token=refresh_token)
