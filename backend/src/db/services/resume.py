from uuid import UUID 
from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession

from ..interfaces.resume import ResumeDAL
from ...schemas.analyzer import ResumeStatusResponse, ShowResumeResponse

async def create_new_resume(id: UUID, created_by: UUID, file_path: str, text: str, session: AsyncSession) -> ResumeStatusResponse:
    async with session.begin():
        resume_dal = ResumeDAL(session)
        resume = await resume_dal.create_resume(id=id, created_by=created_by, file_path=file_path, text=text)

        return ShowResumeResponse(
                id=resume.id,
                created_by=resume.created_by,
                file_path=resume.file_path,
                text=resume.text,
                uploaded_at=resume.uploaded_at,
            )
        
async def get_resume(resume_id: UUID, session: AsyncSession) -> Optional[ShowResumeResponse]:
    async with session.begin():
        resume_dal = ResumeDAL(session)
        resume = await resume_dal.get_resume_by_id(resume_id=resume_id)
        if resume is not None:
            return ShowResumeResponse(
                id=resume.id,
                created_by=resume.created_by,
                file_path=resume.file_path,
                text=resume.text,
                uploaded_at=resume.uploaded_at,
            )
            