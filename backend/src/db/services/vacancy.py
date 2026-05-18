from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional

from ..interfaces.vacancies import VacancyDAL
from ...schemas.vacancy import VacancyCreate, ShowVacancyResponse, ShowVacanciesResponse, VacancyDeleteRequest, VacancyDeleteResponse

async def create_new_vacancy(body: VacancyCreate, session: AsyncSession) -> Optional[ShowVacancyResponse]:
    async with session.begin():
        vacancy_dal = VacancyDAL(session)
    
        vacancy = await vacancy_dal.create_vacancy(
            type=body.type,
            title=body.title,
            description=body.description,
            bot_link=body.bot_link, 
            analyzer_link=body.analyzer_link, 
            created_by=body.created_by
        )
        
        return ShowVacancyResponse(
            vacancy_id=vacancy.id,
            type=vacancy.type,
            title=vacancy.title,
            description=vacancy.description,
            bot_link=vacancy.bot_link, 
            analyzer_link=vacancy.analyzer_link, 
            created_by=vacancy.created_by,
            created_at=vacancy.created_at
        )

async def delete_vacancy_by_id(body: VacancyDeleteRequest, session: AsyncSession) -> Optional[VacancyDeleteResponse]: 
    async with session.begin():
        vacancy_dal = VacancyDAL(session)

        status = await vacancy_dal.delete(vacancy_id=body.id)
        return status 
        
async def get_all_basic_vacancies(session: AsyncSession) -> Optional[ShowVacanciesResponse]:
    async with session.begin():
        vacancy_dal = VacancyDAL(session)

        vacancies_list = await vacancy_dal.get_vacancies()
        
        if vacancies_list is not None: 
            filtered_vacancies = [vacancy for vacancy in vacancies_list if vacancy.type > 0]

            converted_vacancies = [
                ShowVacancyResponse(
                    vacancy_id=vacancy.vacancy_id,
                    type=vacancy.type,
                    title=vacancy.title,
                    description=vacancy.description,
                    bot_link=vacancy.bot_link,
                    analyzer_link=vacancy.analyzer_link,
                    created_by=vacancy.created_by,
                    created_at=vacancy.created_at
                )
                for vacancy in filtered_vacancies
            ]

            if not converted_vacancies:
                return None

            return ShowVacanciesResponse(
                vacancies=converted_vacancies
            )

        return None
    
async def get_all_user_vacancies(user_id: UUID, session: AsyncSession) -> Optional[ShowVacanciesResponse]:
    async with session.begin():
        vacancy_dal = VacancyDAL(session)

        vacancies_list = await vacancy_dal.get_user_vacancies(user_id=user_id)
        
        if vacancies_list is not None: 
            filtered_vacancies = [vacancy for vacancy in vacancies_list if vacancy.type == 0]

            converted_vacancies = [
                ShowVacancyResponse(
                    vacancy_id=vacancy.vacancy_id,
                    type=vacancy.type,
                    title=vacancy.title,
                    description=vacancy.description,
                    bot_link=vacancy.bot_link,
                    analyzer_link=vacancy.analyzer_link,
                    created_by=vacancy.created_by,
                    created_at=vacancy.created_at
                )
                for vacancy in filtered_vacancies
            ]

            if not converted_vacancies:
                return None

            return ShowVacanciesResponse(
                vacancies=converted_vacancies
            )

        return None