from uuid import UUID
from typing import Union 
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from ..models.resume import Resume

class ResumeDAL:
    def __init__(self, db_connect: AsyncSession):
        self.db_connect = db_connect

    async def create_resume(
            self, id: UUID, created_by: UUID, file_path: str, text: str) -> Resume:
        new_resume = Resume(
            id=id, 
            created_by=created_by,
            file_path=file_path,
            text=text
        )
        self.db_connect.add(new_resume)
        await self.db_connect.flush()
        return new_resume
    
    async def get_resume_by_id(self, resume_id: UUID) -> Union[Resume, None]:
        query = select(Resume).where(Resume.id == resume_id)
        result = await self.db_connect.execute(query)
        resume_row = result.fetchone()
        if resume_row is not None:
            return resume_row[0]
