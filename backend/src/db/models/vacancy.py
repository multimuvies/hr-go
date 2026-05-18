import uuid
from sqlalchemy import Column, String, DateTime, Text, Integer, ForeignKey
from datetime import datetime
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID

from .base import Base

# Таблица для хранения информации о вакансиях.
# Содержит данные, необходимые для рассылок, анализа резюме и статистики.
class Vacancy(Base):
    __tablename__ = "vacancies"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    type = Column(Integer, nullable=False) 
    title = Column(String(100), nullable=False)
    description = Column(Text, nullable=True)
    bot_link = Column(String(200), nullable=True)
    analyzer_link = Column(String(200), nullable=True)
    created_by = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    created_at = Column(DateTime, default=datetime.now)

    # Relationships
    created_by_user = relationship("User", back_populates="vacancies")

    # Admin panel
    def __repr__(self):
        return f"ID: {self.id} ; NAME: {self.title}"