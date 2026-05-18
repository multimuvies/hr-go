import uuid
from sqlalchemy import Column, String, DateTime, Text, ForeignKey
from datetime import datetime
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID

from .base import Base

# Хранит загруженные резюме и их оценки. 
# Ссылается на анализ, к которому они принадлежат, и содержит путь к файлу, оценку по 10-балльной шкале и время загрузки.
class Resume(Base):
    __tablename__ = "resumes"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    created_by = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    file_path = Column(String(200), nullable=False)
    text = Column(Text, nullable=True)
    uploaded_at = Column(DateTime, default=datetime.now)

    # Relationships
    created_by_user = relationship("User", back_populates="resumes")

    # Admin panel
    def __repr__(self):
        return f"ID: {self.id} ; TEXT: {self.text[:30]}"