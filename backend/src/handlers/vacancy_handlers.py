from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import  HTTPException, Depends, APIRouter

from ..db import get_db
from ..schemas.vacancy import VacancyCreate, ShowVacancyResponse, ShowVacanciesResponse, VacancyDeleteRequest, VacancyDeleteResponse
from ..db.models.user import User
from ..tools.classes.token import JWTToken
from ..db.services.vacancy import create_new_vacancy, get_all_basic_vacancies, get_all_user_vacancies, delete_vacancy_by_id

vacancy_router = APIRouter()

@vacancy_router.post("/create/", response_model=ShowVacancyResponse)
async def create_vacancy(
    body: VacancyCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(JWTToken.get_current_user_from_token)
) -> ShowVacancyResponse: 
    body.created_by = current_user.id
    new_vacancy = await create_new_vacancy(body, db)
    
    return new_vacancy

@vacancy_router.get("/get_vacancies/", response_model=ShowVacanciesResponse)
async def get_vacancies(
    db: AsyncSession = Depends(get_db)
) -> ShowVacanciesResponse: 
    vacancies_list = await get_all_basic_vacancies(session=db)
    if vacancies_list is None: 
        raise HTTPException(status_code=404, detail="No mentions of vacancies")
    
    return vacancies_list

@vacancy_router.get("/get_user_vacancies/", response_model=ShowVacanciesResponse)
async def get_vacancies(
    current_user: User = Depends(JWTToken.get_current_user_from_token),
    db: AsyncSession = Depends(get_db)
) -> ShowVacanciesResponse: 
    vacancies_list = await get_all_user_vacancies(user_id=current_user.id, session=db)
    if vacancies_list is None: 
        raise HTTPException(status_code=404, detail="No mentions of vacancies")
    
    return vacancies_list

@vacancy_router.delete("/delete/", response_model=VacancyDeleteResponse)
async def delete_vacancy(
    body: VacancyDeleteRequest,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(JWTToken.get_current_user_from_token)
) -> VacancyDeleteResponse: 
    status = await delete_vacancy_by_id(body, db)
    
    return status