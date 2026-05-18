from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import  HTTPException, Depends, APIRouter

from ..db import get_db
from ..db.models.user import User
from ..schemas.balance import (BalanceUpdateRequest, BalanceUpdateResponse, 
                               BalanceGetResponse, BalanceGetRequest)
from ..db.services.user import get_user_by_id, update_balance, get_user_by_id
from ..tools.classes.token import JWTToken

balance_router = APIRouter()

@balance_router.post("/add/", response_model=BalanceUpdateResponse)
async def add_balance(
    body: BalanceUpdateRequest, 
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(JWTToken.get_current_user_from_token),
) -> BalanceUpdateResponse: 
    if body.amount <= 0: 
        raise HTTPException(status_code=400, detail="Amount must be positive")
    user = await get_user_by_id(body.user_id, session=db)
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")

    raised_balance = await update_balance(user_id=body.user_id, amount=body.amount, session=db)
    return raised_balance

@balance_router.post("/deduct/", response_model=BalanceUpdateResponse)
async def deduct_balance(
    body: BalanceUpdateRequest, 
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(JWTToken.get_current_user_from_token),
) -> BalanceUpdateResponse:
    if body.amount <= 0:
        raise HTTPException(status_code=400, detail="Amount must be positive")
    user = await get_user_by_id(body.user_id, session=db)
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    
    deducted_balance = await update_balance(user_id=body.user_id, amount=(-1*(body.amount)), session=db)
    if deducted_balance == -1: 
        raise HTTPException(status_code=400, detail="Not enough money on balance")
    if deducted_balance == None: 
        raise HTTPException(status_code=404, detail="User not found")
    
    return deducted_balance

@balance_router.post("/get/", response_model=BalanceGetResponse)
async def get_balance(
    body: BalanceGetRequest, 
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(JWTToken.get_current_user_from_token),
) -> BalanceGetResponse:
    user = await get_user_by_id(user_id=body.user_id, session=db)
    return BalanceGetResponse(balance=user.balance)