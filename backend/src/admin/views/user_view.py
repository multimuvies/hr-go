from sqladmin import ModelView

from ...db.models import User
from ...tools.classes.hasher import Hasher 

class UserView(ModelView, model=User):
    column_list = [
        User.id, 
        User.username, 
        User.role, 
        User.email, 
        User.created_at,
    ]
    
    column_searchable_list = [
        User.username,
        User.email, 
        User.role,
    ]
    
    column_details_exclude_list = [
        User.password_hash
    ]
    
    can_create = True
    can_edit = True
    can_view_details = True
    can_delete = True
    
    icon = 'fa fa-user'
    name = "Пользователь"
    name_plural = "Пользователи"
    
    async def insert_model(self, request, data):
        print("передаваемое в insert_model:", data) 

        # Хеширование пароля
        data["password_hash"] = Hasher.get_password_hash(data["password_hash"])

        return await super().insert_model(request, data)