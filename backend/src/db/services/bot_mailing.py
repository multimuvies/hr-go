from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession

from ...db import get_db
from ..interfaces.mailing import MailingDAL
from ...schemas.mailing import MailingSaveFromTG, MailingSaveFromTGResponse

async def save_mailing_stats(body: MailingSaveFromTG, session: AsyncSession = None) -> MailingSaveFromTGResponse:
    if not session:
        session = await anext(get_db())

    async with session.begin():
        mailing_dal = MailingDAL(session)

        mailing = await mailing_dal.save_tg_mailing(
            user_id=body.user_id,
            tg_user_id=body.tg_user_id,
            response=body.response,
            mail_message=body.mail_message
        )
        
        if mailing is None: 
            return MailingSaveFromTGResponse(status=False) 
        
        return MailingSaveFromTGResponse(status=True) 
    

