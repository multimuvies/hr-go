from pydantic import BaseModel

class ChatsParse(BaseModel):
    text: str

class MembersParse(BaseModel):
    chat: str

class StatsResponse(BaseModel):
    users: int
    users_vacancy: int
