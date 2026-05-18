from functools import wraps

from ...db.engine import get_session_factory

def db_session(handler):
    @wraps(handler)
    async def wrapper(*args, **kwargs):
        async_session = get_session_factory()  # Получить фабрику
        # async_session = session_maker() 
        async with async_session() as session:
            try:
                kwargs['db'] = session
                return await handler(*args, **kwargs)
            except Exception as e:
                print(f"Error in db_session: {e}")
                raise
    return wrapper