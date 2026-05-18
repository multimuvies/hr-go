from sqladmin import ModelView

from ...db.models import Resume

class ResumeView(ModelView, model=Resume):
    column_list = [
        Resume.id, 
        Resume.created_by, 
        Resume.text,
        Resume.uploaded_at, 
    ]
    
    column_searchable_list = [
        Resume.created_by,
    ]
    
    can_create = True
    can_edit = True
    can_view_details = True
    can_delete = True
    
    icon = 'fa fa-address-book'
    name = "Резюме"
    name_plural = "Резюме"
