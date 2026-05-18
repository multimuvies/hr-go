from uuid import UUID
from datetime import datetime
from pydantic import BaseModel
from typing import List, Optional

class VacancyCreate(BaseModel):
    type:            int 
    title:           str 
    description:     str
    bot_link:        str
    analyzer_link:   str
    created_by:      Optional[UUID] = None

class ShowVacancyResponse(BaseModel):
    vacancy_id:      UUID
    type:            int 
    title:           str 
    description:     str
    bot_link:        str
    analyzer_link:   str
    created_by:      UUID
    created_at:      datetime

class ShowVacanciesResponse(BaseModel):
    vacancies:      List[ShowVacancyResponse]
       
class VacancyDeleteRequest(BaseModel): 
    id:             UUID
    
class VacancyDeleteResponse(BaseModel): 
    status:         bool
