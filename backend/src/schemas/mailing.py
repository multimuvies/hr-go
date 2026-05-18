from uuid import UUID
from pydantic import BaseModel
from typing import List
from datetime import datetime

class MailingCreate(BaseModel):
    vacancy_type: int 
    mail_message: str
    tg_bot_token: str
    tg_bot_questions: List[str]
    tg_user_links: List[str]

class ShowMailingResponse(BaseModel):
    id: UUID
    vacancy_type: int 
    mail_message: str
    tg_user_links: List[str]
    created_by: UUID
    created_at: datetime

class MailingCreateResponse(BaseModel):
    status: bool

class MailingSaveFromTGResponse(BaseModel):
    status: bool

class MailingSaveFromTG(BaseModel):
    user_id: UUID
    tg_user_id: int
    mail_message: str
    response: dict[str, str]
