import os
import uuid
import aiofiles
from typing import List
from pathlib import Path
from docx import Document
from PyPDF2 import PdfReader
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import File, UploadFile, HTTPException, Depends, APIRouter

from ..db import get_db
from ..db.models.user import User
from ..tools.classes.token import JWTToken
from ..schemas.analyzer import ResumeStatusResponse, ChatRequest, ChatResponse
from ..db.services.resume import create_new_resume, get_resume
from ..tools.classes.chatgpt import chat_gpt_session
from ..tools.static.prompt import server_static_prompt

analyzer_router = APIRouter()

# CONST 
UPLOADS_DIR = f"{os.path.abspath(os.curdir)}/uploads"

@analyzer_router.post("/upload/", response_model=ResumeStatusResponse)
async def upload_file(
    files: List[UploadFile] = File(...),
    current_user: User = Depends(JWTToken.get_current_user_from_token),
    db: AsyncSession = Depends(get_db), 
) -> ResumeStatusResponse:
    os.makedirs(UPLOADS_DIR, exist_ok=True) # Проверка и создание папки uploads
    responses = []
    
    for file in files:
            # Валидация формата файла
            if not (file.filename.endswith(".pdf") or file.filename.endswith(".docx")):
                raise HTTPException(status_code=405, detail=f"Format Not Allowed for file {file.filename}")
            
            # Генерация уникального имени файла
            file_id = uuid.uuid4()
            file_extension = file.filename.split(".")[-1]
            file_path = Path(UPLOADS_DIR) / f"{file_id}.{file_extension}"

            # Сохранение файла
            async with aiofiles.open(file_path, "wb") as f:
                content = await file.read()
                await f.write(content)
            
            # Извлечение текста из файла
            text = ""
            try:
                if file_extension == "pdf":
                    pdf_reader = PdfReader(str(file_path))
                    text = "".join(page.extract_text() or "" for page in pdf_reader.pages)
                elif file_extension == "docx":
                    doc = Document(file_path)
                    text = "\n".join([paragraph.text for paragraph in doc.paragraphs])
            except Exception as e:
                raise HTTPException(status_code=500, detail=f"Problem with file reading {file.filename}: {str(e)}")
            
            # Сохранение записи в БД
            new_resume = await create_new_resume(
                id=file_id,
                created_by=current_user.id,
                file_path=str(file_path),
                text=text,
                session=db
            )
            responses.append(new_resume.id)  # Добавляем результат в список

    if responses: 
        return ResumeStatusResponse(upload_status=True, file_ids=responses)
    return ResumeStatusResponse(upload_status=False, file_ids=None)



@analyzer_router.post("/process-files/", response_model=List[ChatResponse])
async def process_files(
    request: ChatRequest,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(JWTToken.get_current_user_from_token),
) -> List[ChatResponse]:
    # Поиск всех файлов в БД
    responses = []
    for file_id in request.file_ids:
        resume = await get_resume(resume_id=file_id, session=db)
        if resume is None:
            raise HTTPException(status_code=404, detail=f"File with UUID {file_id} not found")

        # Получение текста файла
        file_text = resume.text

        # Подготовка сообщения для OpenAI API
        message_to_gpt = f"РЕЗЮМЕ: {file_text}"
        try:
            response = await chat_gpt_session.chat_gpt_session_text(
                messages=[{"role": "system", "content": message_to_gpt}],
                server_prompt=server_static_prompt,
                user_prompt=request.user_prompt
            )
            responses.append(ChatResponse(text=response['choices'][0]['message']['content']))
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Error OpenAI API for file {file_id}: {str(e)}")

    return responses