import uuid
from sqlalchemy import Column, DateTime, Text, Integer, ForeignKey
from datetime import datetime
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID

from .base import Base

# Управляет задачами рассылок. 
# Содержит информацию о вакансиях, связанных с рассылками, описание бота, текст первых сообщений, напоминаний, статус рассылки и стоимость. 
# Связывает рассылку с пользователем, который её создал.
class Mailing(Base):
    __tablename__ = "mailings"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    vacancy_type = Column(Integer, nullable=False)
    mail_message = Column(Text, nullable=True)
    tg_user_links = Column(Text, nullable=True)
    created_by = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    created_at = Column(DateTime, default=datetime.now)

    # Relationships
    created_by_user = relationship("User", back_populates="mailings")

    # Admin panel
    def __repr__(self):
        return f"ID: {self.id} ; tg IDs: {self.tg_user_links}"