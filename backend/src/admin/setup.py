from sqladmin import Admin

from ..db.engine import get_new_engine_and_session_factory
from .views import (UserView, VacancyView, 
                    ResumeView,MailingView, )

def setup_admin(app):
    engine, _ = get_new_engine_and_session_factory()
    admin = Admin(
        app=app, 
        engine=engine,
        title="HR GO Admin", 
        base_url="/admin", 
        debug=True,
    )

    admin.add_view(UserView)
    admin.add_view(VacancyView)
    admin.add_view(ResumeView)
    admin.add_view(MailingView)
    