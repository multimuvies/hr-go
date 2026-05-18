from sqladmin import ModelView

from ...db.models import Mailing

class MailingView(ModelView, model=Mailing):
    column_list = [
        Mailing.id, 
        Mailing.mail_message,
        Mailing.vacancy_type,
        Mailing.tg_user_links,
        Mailing.created_by,
        Mailing.created_at, 
    ]
    
    column_searchable_list = [
        Mailing.tg_user_links, 
        Mailing.created_by,
    ]
    
    can_create = True
    can_edit = True
    can_view_details = True
    can_delete = True
    
    icon = 'fa fa-paper-plane'
    name = "Рассылка"
    name_plural = "Рассылки"
