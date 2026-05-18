from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends, APIRouter

from ..db import get_db
from ..schemas.mailing import MailingCreate, MailingCreateResponse
from ..db.models.user import User
from ..tools.classes.token import JWTToken
from ..db.services.mailing import create_new_mailing, get_mailings_for_stats

mailing_router = APIRouter()

@mailing_router.post("/send/", response_model=MailingCreateResponse)
async def create_mailing(
    body: MailingCreate,
    db: AsyncSession = Depends(get_db), 
    current_user: User = Depends(JWTToken.get_current_user_from_token),
) -> MailingCreateResponse: 
    new_mailing = await create_new_mailing(body, current_user, db)
    
    return new_mailing

@mailing_router.post("/stats/")
async def get_mailings_stats(
    db: AsyncSession = Depends(get_db), 
    current_user: User = Depends(JWTToken.get_current_user_from_token),
) -> dict: 
    dict_to_resp = await get_mailings_for_stats(user_id=current_user.id, session=db)
    
    return dict_to_resp
