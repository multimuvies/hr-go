import os
import asyncio
from typing import Dict
from PyPDF2 import PdfReader
from docx import Document
import aiofiles
import uuid

UPLOADS_DIR = "uploads"

async def ensure_uploads_directory():
    """
    Проверяет наличие папки uploads и создает ее, если она отсутствует.
    """
    if not os.path.exists(UPLOADS_DIR):
        os.makedirs(UPLOADS_DIR)

async def save_file(file_content: bytes, original_extension: str) -> str:
    """
    Сохраняет файл в папку uploads с уникальным именем (UUID).
    Возвращает путь к сохраненному файлу.
    """
    await ensure_uploads_directory()
    unique_filename = f"{uuid.uuid4()}{original_extension}"
    file_path = os.path.join(UPLOADS_DIR, unique_filename)
    
    async with aiofiles.open(file_path, mode="wb") as f:
        await f.write(file_content)
    
    return file_path

async def process_document(file_content: bytes, original_extension: str) -> Dict[str, str]:
    """
    Функция для обработки содержимого файла (PDF или DOCX).
    Загружает файл, сохраняет его в папку uploads, а затем обрабатывает.
    """
    file_path = await save_file(file_content, original_extension)
    
    if original_extension == ".pdf":
        return await asyncio.to_thread(_process_pdf, file_path)
    elif original_extension == ".docx":
        return await asyncio.to_thread(_process_docx, file_path)

def _process_pdf(file_path: str) -> Dict[str, str]:
    """
    Обработка PDF файла.
    """
    pdf_reader = PdfReader(file_path)
    text = ""
    
    for page in pdf_reader.pages:
        text += page.extract_text() or ""
    
    return {"content": text}

def _process_docx(file_path: str) -> Dict[str, str]:
    """
    Обработка DOCX файла.
    """
    doc = Document(file_path)
    text = ""
    
    for para in doc.paragraphs:
        text += para.text + "\n"
    
    return {"content": text}