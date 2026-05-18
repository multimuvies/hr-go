from uuid import UUID
from typing import List
from typing import Optional
from sqlalchemy import select, delete
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession

from ..models.vacancy import Vacancy
from ...schemas.vacancy import ShowVacancyResponse, VacancyDeleteResponse

class VacancyDAL:
    def __init__(self, db_connect: AsyncSession):
        self.db_connect = db_connect

    async def create_vacancy(
        self, type: str, title: str, description: str, bot_link: str, analyzer_link: str, created_by: UUID
    ) -> Vacancy:
        new_vacancy = Vacancy(
            type=type,
            title=title,
            description=description,
            bot_link=bot_link, 
            analyzer_link=analyzer_link, 
            created_by=created_by
        )
        self.db_connect.add(new_vacancy)
        await self.db_connect.flush()
        return new_vacancy

    async def delete(self, vacancy_id: UUID) -> Optional[VacancyDeleteResponse]:
        try:
            query = delete(Vacancy). \
                where(Vacancy.id == vacancy_id)
            await self.db_connect.execute(query)
            await self.db_connect.commit()
            return VacancyDeleteResponse(status=True)
        except SQLAlchemyError as e:
            print(f"Ошибка при удалении пользователя: {e}")
            await self.db_connect.rollback()
            return VacancyDeleteResponse(status=False)

    async def get_vacancies(self) -> Optional[List[ShowVacancyResponse]]:
        query = select(Vacancy)
        result = await self.db_connect.execute(query)
        vacancies = result.scalars().all()

        if vacancies:
            return [
                ShowVacancyResponse(
                    vacancy_id=vacancy.id,
                    type=vacancy.type,
                    title=vacancy.title,
                    description=vacancy.description,
                    bot_link=vacancy.bot_link,
                    analyzer_link=vacancy.analyzer_link,
                    created_by=vacancy.created_by,
                    created_at=vacancy.created_at
                )
                for vacancy in vacancies
            ]

        return None
    
    async def get_user_vacancies(self, user_id: UUID) -> Optional[List[ShowVacancyResponse]]:
        query = select(Vacancy).where(Vacancy.created_by == user_id)
        result = await self.db_connect.execute(query)
        vacancies = result.scalars().all()

        if vacancies:
            return [
                ShowVacancyResponse(
                    vacancy_id=vacancy.id,
                    type=vacancy.type,
                    title=vacancy.title,
                    description=vacancy.description,
                    bot_link=vacancy.bot_link,
                    analyzer_link=vacancy.analyzer_link,
                    created_by=vacancy.created_by,
                    created_at=vacancy.created_at
                )
                for vacancy in vacancies
            ]

        return None
