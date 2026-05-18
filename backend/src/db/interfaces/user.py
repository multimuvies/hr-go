from uuid import UUID
from typing import Optional
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy import update, select, delete, and_
from sqlalchemy.ext.asyncio import AsyncSession

from ..models.user import User

class UserDAL:
    def __init__(self, db_connect: AsyncSession):
        self.db_connect = db_connect

    async def create_user(
        self, username: str, email: str, role: UUID, password_hash: str
    ) -> User:
        new_user = User(
            username=username,
            email=email,
            role=role,
            password_hash=password_hash,
        )
        self.db_connect.add(new_user)
        await self.db_connect.flush()
        return new_user

    async def is_username_taken(self, usernmame: str) -> bool: 
        query = select(User).where(User.username == usernmame)
        result = await self.db_connect.execute(query)
        user = result.scalars().first()
        if user is not None: 
            return True
        return False
    
    async def is_email_taken(self, email: str) -> bool: 
        query = select(User).where(User.email == email)
        result = await self.db_connect.execute(query)
        user = result.scalars().first()
        if user is not None: 
            return True
        return False

    async def get_user_by_id(self, user_id: UUID) -> Optional[User]: 
        query = select(User).where(User.id == user_id)
        result = await self.db_connect.execute(query)
        user_row = result.fetchone()
        if user_row is not None:
            return user_row[0]
        
    async def get_user_by_username(self, username: str) -> Optional[User]:
        query = select(User).where(User.username == username)
        result = await self.db_connect.execute(query)
        user_row = result.fetchone()
        if user_row is not None:
            return user_row[0]
                
    async def get_user_by_email(self, email: str) -> Optional[User]: 
        query = select(User).where(User.email == email)
        result = await self.db_connect.execute(query)
        user_row = result.fetchone()
        if user_row is not None:
            return user_row[0]
    
    async def update_user(self, user_id: UUID, **kwargs) -> Optional[User]: 
        query = update(User). \
                where(and_(User.id == user_id, User.is_active == True)). \
                values(kwargs). \
                returning(User)
        result = await self.db_connect.execute(query)
        updated_user = result.fetchone()
        if updated_user is not None: 
            return updated_user[0]
        
    async def deactivate_user(self, user_id: UUID) -> bool: 
        query = update(User). \
            where(and_(User.id == user_id, User.is_active == True)). \
            values(is_active=False). \
            returning(User.id)
        response = await self.db_connect.execute(query)
        deleted_user = response.fetchone()
        if deleted_user is not None: 
            return True 
        return False
           
    #            - - - Deprecated - - -            #  
    async def delete_user(self, user_id: UUID) -> bool:
        try:
            query = delete(User). \
                where(User.id == user_id)
            await self.db_connect.execute(query)
            await self.db_connect.commit()
            return True
        except SQLAlchemyError as e:
            print(f"Ошибка при удалении пользователя: {e}")
            await self.db_connect.rollback()
            return False
    #            - - - - - - - - - - -            #  
    
    async def update_balance(self, user_id: UUID, amount: float) -> Optional[User]:
        user = await self.get_user_by_id(user_id)
        if not user:
            return None
        if (user.balance + amount) < 0:
            return -1
        user.balance += amount
        await self.db_connect.flush()
        return user
    