from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional

from ..interfaces.user import UserDAL
from ...schemas.user import UserCreate, ShowUserResponse, UserDeactivateResponse, UserDeleteResponse
from ...schemas.roles import RoleCreate, ShowRoleResponse, ShowRolesResponse, ShowRoleRequest
from ...schemas.balance import BalanceUpdateResponse
from ...tools.classes.hasher import Hasher

async def create_new_user(body: UserCreate, session: AsyncSession) -> Optional[ShowUserResponse]:
    async with session.begin():
        user_dal = UserDAL(session)
        
        if await user_dal.is_username_taken(body.username) or await user_dal.is_email_taken(body.email): 
            return 409
        
        user = await user_dal.create_user(
            username=body.username,
            email=body.email,
            role=body.role,
            password_hash=Hasher.get_password_hash(body.password),
        )
        
        return ShowUserResponse(
            id=user.id,
            username=user.username,
            email=user.email,
            role=user.role,
            balance=user.balance,
        )

async def update_balance(user_id: UUID, amount: float, session: AsyncSession) -> Optional[BalanceUpdateResponse]:
    async with session.begin():
        user_dal = UserDAL(session)
        user = await user_dal.update_balance(user_id, amount)
        if user is not None and user != -1: 
            return BalanceUpdateResponse(user_id=user.id, balance=user.balance)
        return user

async def get_user_by_id(user_id: UUID, session: AsyncSession) -> Optional[ShowUserResponse]:
    async with session.begin():
        user_dal = UserDAL(session)     
        user = await user_dal.get_user_by_id(user_id)
        if user:
            return ShowUserResponse(
                id=user.id,
                username=user.username,
                email=user.email,
                role=user.role,
                balance=user.balance,
            )
        return None

async def get_user_by_email(email: str, session: AsyncSession) -> Optional[ShowUserResponse]: 
    async with session.begin(): 
        user_dal = UserDAL(session)
        user = await user_dal.get_user_by_email(email=email)
        if user is not None:
            return ShowUserResponse(
                id=user.id,
                username=user.username,
                email=user.email,
                role=user.role,
                balance=user.balance,
            )


async def update_user(user_id: UUID, updated_user_params: dict, session: AsyncSession) -> Optional[ShowUserResponse]: 
    async with session.begin(): 
        user_dal = UserDAL(session)

        if ("username" in updated_user_params and await user_dal.is_username_taken(updated_user_params["username"])
            or 
            "email" in updated_user_params and await user_dal.is_email_taken(updated_user_params["email"])
        ): 
            return None
        
        updated_user = await user_dal.update_user(
            user_id=user_id, 
            **updated_user_params
        )

        return ShowUserResponse(
            id=updated_user.id, 
            username=updated_user.username, 
            email=updated_user.email, 
            role=updated_user.role,
            balance=updated_user.balance
        )
    
async def get_user_by_username(username: str, session: AsyncSession) -> Optional[ShowUserResponse]:
    async with session.begin(): 
        user_dal = UserDAL(session)
        user = await user_dal.get_user_by_username(username=username)
        if user is not None:
            return ShowUserResponse(
                id=user.id,
                username=user.username,
                email=user.email,
                role=user.role,
                balance=user.balance,
            )
        
async def verify_user(email: str, username: str, password: str, session: AsyncSession) -> Optional[ShowUserResponse]:
    async with session.begin():
        user_dal = UserDAL(session)
        if email:
            user = await user_dal.get_user_by_email(email=email)
        elif username:
            user = await user_dal.get_user_by_username(username=username)
        else: 
            return None
        
        if user is not None:
            if not Hasher.verify_password(password, user.password_hash):
                return None
            
            return ShowUserResponse(
                id=user.id,
                username=user.username,
                email=user.email,
                role=user.role,
                balance=user.balance,
            )
    
async def find_user(id: Optional[UUID], email: Optional[str], username: Optional[str], session: AsyncSession) -> Optional[ShowUserResponse]:
    if id:
        return await get_user_by_id(id, session)
    elif email:
        return await get_user_by_email(email, session)
    elif username:
        return await get_user_by_username(username, session)
    return None

async def deactivate_user(user_id: UUID, session: AsyncSession) -> UserDeactivateResponse: 
    async with session.begin(): 
        user_dal = UserDAL(session)

        user_deactivation_status = await user_dal.deactivate_user(user_id=user_id)
        return UserDeactivateResponse(status=user_deactivation_status)
    
#            - - - Deprecated - - -            #  
async def delete_user_by_id(user_id: UUID, session: AsyncSession) -> UserDeleteResponse: 
    async with session.begin():
        user_dal = UserDAL(session)

        user_deletion_status = await user_dal.delete_user(user_id=user_id)
        return UserDeleteResponse(status=user_deletion_status)