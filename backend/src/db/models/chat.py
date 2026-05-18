import uuid
from sqlalchemy import Column, String, DateTime, Integer, Text
from datetime import datetime
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID

from .base import Base

# Хранит информацию о чатах, которые используются для парсинга и анализа. 
# Содержит поля для названия, описания, ссылки, количества участников и ключевого слова, по которому осуществляется поиск.
class Chat(Base):
    __tablename__ = "chats"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(100), nullable=False)
    description = Column(Text, nullable=True)
    link = Column(String(200), nullable=False)
    members_count = Column(Integer, default=0)
    keyword = Column(String(50), nullable=False)
    created_at = Column(DateTime, default=datetime.now)

    # Relationships
    chat_members = relationship("ChatMember", back_populates="chat")
