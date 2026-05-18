import uuid
from sqlalchemy import Column, String, DateTime, ForeignKey
from datetime import datetime
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID

from .base import Base

# Таблица предназначена для хранения информации о чатах, найденных по ключевым словам.
# Используется для анализа и последующего взаимодействия с этими чатами.
class ChatMember(Base):
    __tablename__ = "chat_members"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    chat_id = Column(UUID(as_uuid=True), ForeignKey("chats.id"), nullable=False)
    user_link = Column(String(200), nullable=False)
    added_at = Column(DateTime, default=datetime.now)

    # Relationships
    chat = relationship("Chat", back_populates="chat_members")