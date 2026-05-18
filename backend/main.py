import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.handlers import (analyzer_router, auth_router,
                        user_router, balance_router, 
                        vacancy_router, mailing_router,
                        tg_router,
                    )

app = FastAPI(
    title="HR GO"
)

origins = [
    "http://localhost:3000",  
    "http://127.0.0.1:3000",  
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router, prefix="/auth", tags=["Auth"])
app.include_router(balance_router, prefix="/balance", tags=["Balance"])
app.include_router(user_router, prefix="/user", tags=["User"])
app.include_router(analyzer_router, prefix="/analyzer", tags=["Analyzer"])
app.include_router(vacancy_router, prefix="/vacancy", tags=["Vacancy"])
app.include_router(mailing_router, prefix="/mailing", tags=["Mailing"])
app.include_router(tg_router, prefix="/parse", tags=["Parse"])

# Настройка SQLAlchemy Admin
from src.admin.setup import setup_admin  
setup_admin(app)

if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8000)