from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import  HTTPException, Depends, APIRouter

from ..db import get_db
from ..db.models.user import User
from ..tools.classes.token import JWTToken
from ..schemas.user import (UserCreate, UserCreateRequest,
                            ShowUserRequest, ShowUserResponse, 
                            UserDeactivateRequest, UserDeactivateResponse,
                            UserUpdatedRequest,)
from ..db.services.user import create_new_user, find_user, deactivate_user, update_user, get_user_by_id

user_router = APIRouter()


@user_router.post("/create/", response_model=ShowUserResponse)
async def create_user(
    body: UserCreateRequest,
    db: AsyncSession = Depends(get_db)
) -> ShowUserResponse:
    new_user = await create_new_user(
        body=UserCreate(
            username=body.username,
            email=body.email,
            password=body.password,
        ),
        session=db
    )
    
    if new_user == 409: 
        raise HTTPException(status_code=409, detail="Username or email already taken")
    return new_user

@user_router.post("/get/", response_model=ShowUserResponse)
async def get_user(
    body: ShowUserRequest,
    current_user: User = Depends(JWTToken.get_current_user_from_token),
    db: AsyncSession = Depends(get_db)
) -> ShowUserResponse: 
    user_info = await find_user(id=body.id, email=body.email, username=body.username, session=db)
    if user_info is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user_info

@user_router.patch("/update/", response_model=ShowUserResponse)
async def update(
    body: UserUpdatedRequest, 
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(JWTToken.get_current_user_from_token),
) -> ShowUserResponse: 
    updated_user_params = body.model_dump(exclude_none=True, exclude={"id"})
    if updated_user_params == {}: 
        raise HTTPException(status_code=422, detail="At least one parameter for user update info should be provided")

    user_id= await get_user_by_id(user_id=body.id, session=db)
    if user_id is None:
        raise HTTPException(status_code=404, detail=f"User with id {body.id} not found.")
    
    # if not check_user_permissions(target_user=user_for_update, current_user=current_user):
    #     raise HTTPException(status_code=403, detail="Forbidden")

    updated_user = await update_user(user_id=body.id, session=db, updated_user_params=updated_user_params)
    if updated_user is None: 
        raise HTTPException(status_code=409, detail="Username or email already taken")
    
    return updated_user


@user_router.delete("/delete/", response_model=UserDeactivateResponse)
async def delete_user(
    body: UserDeactivateRequest, 
    current_user: User = Depends(JWTToken.get_current_user_from_token),
    db: AsyncSession = Depends(get_db),
) -> UserDeactivateResponse: 
    deactivation_status = await deactivate_user(user_id=body.id, session=db)

    return deactivation_status