from uuid import UUID
from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional
from fastapi import File, UploadFile

class UploadFileResponse(BaseModel):
    file: UploadFile = File(...)

class ChatRequest(BaseModel):
    file_ids: List[UUID]
    user_prompt: str

class ChatResponse(BaseModel):
    text:   str

class ResumeCreate(BaseModel): 
    id:             UUID
    created_by:     UUID
    file_path:      str
    text:           str

class ResumeStatusResponse(BaseModel):
    upload_status:  bool
    file_ids:       List[UUID]

class ShowResumeResponse(ResumeCreate):
    uploaded_at:   datetime