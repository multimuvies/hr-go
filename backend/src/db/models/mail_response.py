import uuid
from sqlalchemy import Column, DateTime, Text, Integer, ForeignKey, ARRAY
from sqlalchemy.ext.mutable import MutableList
from datetime import datetime
from sqlalchemy.dialects.postgresql import UUID

from .base import Base

class MailResponse(Base):
    __tablename__ = "mail_responses"    

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), nullable=False)
    mail_message = Column(Text, nullable=True)
    mail_questions = Column(ARRAY(Text), nullable=False)
    user_responses = Column(ARRAY(Text), nullable=False)
    tg_user_id = Column(Integer, nullable=False)
    created_at = Column(DateTime, default=datetime.now)
