from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession

from ..interfaces.mailing import MailingDAL
from ...schemas.mailing import MailingCreate, MailingCreateResponse
from ...tools.classes.tg_bot import start_bot

async def create_new_mailing(body: MailingCreate, user: UUID, session: AsyncSession) -> MailingCreateResponse:
    async with session.begin():
        mailing_dal = MailingDAL(session)

        mailing = await mailing_dal.create_mailing(
            vacancy_type=body.vacancy_type,
            mail_message=body.mail_message, 
            tg_user_links=body.tg_user_links, 
            created_by=user.id,
        )
        
        if mailing is None: 
            return MailingCreateResponse(status=False) 
        
        thread = start_bot(
            token=body.tg_bot_token,
            start_message=body.mail_message,
            questions=body.tg_bot_questions,
            user_id=user.id
        )
        
        return MailingCreateResponse(status=True) 
    

async def get_mailings_for_stats(user_id: UUID, session: AsyncSession) -> dict:
    async with session.begin():
        mailing_dal = MailingDAL(session)

        # Получаем все рассылки пользователя
        mailing_list = await mailing_dal.get_all_user_mailings(user_id=user_id)
        
        if not mailing_list:
            return {
                "total_users_messaged": 0,
                "unique_contacts_received": 0,
                "users_messaged_by_vacancy": {},
                "contacts_received_by_vacancy": {}
            }

        # Подсчёт уникальных контактов
        unique_contacts = set(link for mailing in mailing_list for link in mailing.tg_user_links)
        unique_contacts_count = len(unique_contacts)

        # Разбивка по вакансиям
        users_messaged_by_vacancy = {}

        for mailing in mailing_list:
            vacancy_type = mailing.vacancy_type

            if vacancy_type not in users_messaged_by_vacancy:
                users_messaged_by_vacancy[vacancy_type] = 0

            users_messaged_by_vacancy[vacancy_type] += len(mailing.tg_user_links)

        return {
            "unique_contacts_received": unique_contacts_count,
            "users_messaged_by_vacancy": users_messaged_by_vacancy,
        }