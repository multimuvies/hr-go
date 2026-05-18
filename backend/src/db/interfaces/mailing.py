from uuid import UUID
from sqlalchemy import select
from typing import Optional, List
from sqlalchemy.ext.asyncio import AsyncSession

from ..models.mailing import Mailing
from ..models.mail_response import MailResponse
from ...schemas.mailing import ShowMailingResponse

class MailingDAL:
    def __init__(self, db_connect: AsyncSession):
        self.db_connect = db_connect

    async def create_mailing(
        self,
        vacancy_type: str,
        mail_message: str,
        tg_user_links: List[str],
        created_by: UUID
    ) -> Mailing:
        new_mailing = Mailing(
            vacancy_type=vacancy_type,
            mail_message=mail_message,
            tg_user_links=" ".join(tg_user_links),
            created_by=created_by
        )
        self.db_connect.add(new_mailing)
        await self.db_connect.flush()
        return new_mailing
    
    async def get_all_user_mailings(self, user_id: UUID) -> Optional[List[ShowMailingResponse]]: 
        query = select(Mailing).where(Mailing.created_by == user_id)
        result = await self.db_connect.execute(query)
        mailings = result.scalars().all()

        if mailings:
            return [
                ShowMailingResponse(
                    id=mailing.id,
                    vacancy_type=mailing.vacancy_type, 
                    mail_message=mailing.mail_message,
                    tg_user_links=mailing.tg_user_links.split(" "),
                    created_by=mailing.created_by, 
                    created_at=mailing.created_at,
                )
                for mailing in mailings
            ]

        return None
    
    async def save_tg_mailing(self, user_id: UUID, mail_message: str, tg_user_id: int, response: dict[str, str]) -> MailResponse:
        questions = []
        answers = []
        for i in response:
            questions.append(i)
            answers.append(response[i])
        mail_response = MailResponse(
            user_id=user_id,
            tg_user_id=tg_user_id,
            mail_message=mail_message,
            mail_questions=questions,
            user_responses=answers
        )
        self.db_connect.add(mail_response)
        await self.db_connect.flush()
        return mail_response

