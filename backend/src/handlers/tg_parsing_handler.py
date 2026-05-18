from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import  HTTPException, Depends, APIRouter
from fastapi.responses import FileResponse
import aiohttp

from ..db import get_db
from ..db.models.user import User
from ..tools.classes.token import JWTToken
from ..tools.classes.tg_client import client
from ..schemas.telegram import ChatsParse, MembersParse, StatsResponse

tg_router = APIRouter()

@tg_router.post("/chats/", response_model=None)
async def parse_chats(
    body: ChatsParse,
    current_user: User = Depends(JWTToken.get_current_user_from_token),
    db: AsyncSession = Depends(get_db)
) -> FileResponse: 
    response = await client.parse_chats(
        text=body.text
    )
    if not response:
        raise HTTPException(status_code=500, detail="Something went wrong")
    return FileResponse(path=response)

@tg_router.post("/members/", response_model=None)
async def parse_chats(
    body: MembersParse,
    current_user: User = Depends(JWTToken.get_current_user_from_token),
    db: AsyncSession = Depends(get_db)
) -> FileResponse: 
    response = await client.parse_members(
        chat=body.chat
    )
    if not response:
        raise HTTPException(status_code=500, detail="Something went wrong")
    return FileResponse(path=response)

@tg_router.post("/stats", response_model=StatsResponse)
async def get_stats(
    current_user: User = Depends(JWTToken.get_current_user_from_token),
    db: AsyncSession = Depends(get_db)
) -> StatsResponse:
    response = await client.get_statistics()

    if response is None:
        raise HTTPException(status_code=500, detail="Something went wrong")
    
    return StatsResponse(
        users=response,
        users_vacancy=response
    )
