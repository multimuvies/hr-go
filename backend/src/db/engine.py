from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from contextvars import ContextVar  
from ..settings import Config


_async_session_factory: ContextVar[async_sessionmaker] = ContextVar("async_session_factory", default=None)
_engine: ContextVar[create_async_engine] = ContextVar("engine", default=None)


def get_new_engine_and_session_factory():
    engine = create_async_engine(Config.DATABASE_URL, future=True, echo=True)
    async_session = async_sessionmaker(engine, expire_on_commit=False)

    _engine.set(engine)
    _async_session_factory.set(async_session)
    return engine, async_session


def get_engine():
    engine = _engine.get()
    if engine is None:
        raise RuntimeError("Engine is not set for the current event loop.")
    return engine


def get_session_factory():
    session_maker = _async_session_factory.get()
    if session_maker is None:
        raise RuntimeError("Session factory is not set for the current event loop.")
    return session_maker


async def get_db():
    session_maker = get_session_factory() 
    session: AsyncSession = session_maker()

    try:
        yield session
    finally:
        await session.close()


# from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker

# from ..settings import Config

# # Для создания фабрики сессий 
# engine = create_async_engine(Config.DATABASE_URL, future=True, echo=True)

# # Сама фабрика сессий подключения с бд 
# async_session = async_sessionmaker(engine, expire_on_commit=False)
