import uuid
from sqlalchemy import Column, String, DateTime, Float, Boolean, ForeignKey
from datetime import datetime
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID

from .base import Base

# Таблица для хранения информации о пользователях, их данных и ролях.
# Используется для аутентификации, авторизации и идентификации действий.
class User(Base):
    __tablename__ = 'users'

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    username = Column(String(50), unique=True, nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    role = Column(String(100), unique=False, nullable=False, default="user")
    password_hash = Column(String(200), nullable=False)
    balance = Column(Float, default=0.0)
    created_at = Column(DateTime, default=datetime.now)
    is_active = Column(Boolean, default=True)

    # Связи
    vacancies = relationship("Vacancy", back_populates="created_by_user")
    mailings = relationship("Mailing", back_populates="created_by_user")
    resumes = relationship("Resume", back_populates="created_by_user")

    # Admin panel
    def __repr__(self):
        return f"EMAIL: {self.email} ; NAME: {self.username}"