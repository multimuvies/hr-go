from sqladmin import ModelView

from ...db.models import Vacancy

class VacancyView(ModelView, model=Vacancy):
    column_list = [
        Vacancy.id, 
        Vacancy.type,
        Vacancy.title, 
        Vacancy.description, 
        Vacancy.created_by,
        Vacancy.bot_link,
        Vacancy.created_at, 
    ]
    
    column_searchable_list = [
        Vacancy.title,
    ]
    
    can_create = True
    can_edit = True
    can_view_details = True
    can_delete = True
    
    icon = 'fa fa-suitcase'
    name = "Вакансия"
    name_plural = "Вакансии"
