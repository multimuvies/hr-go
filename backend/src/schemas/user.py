from uuid import UUID
from typing import Optional
from pydantic import BaseModel

class UserCreateRequest(BaseModel): 
    username:   str
    email:      str
    password:   str

class UserCreate(UserCreateRequest):
    role:       Optional[str] = None

class ShowUserRequest(BaseModel): 
    id:         Optional[str] = None
    email:      Optional[str] = None
    username:   Optional[str] = None

class ShowUserResponse(BaseModel):
    id:         Optional[UUID] = None
    username:   Optional[str] = None
    email:      Optional[str] = None
    role:       Optional[str] = None
    balance:    Optional[float] = None

class UserDeactivateRequest(BaseModel): 
    id:         UUID

class UserDeactivateResponse(BaseModel): 
    status:     bool

#            - - - Deprecated - - -           #  
class UserDeleteRequest(BaseModel): 
    id:         UUID

class UserDeleteResponse(BaseModel): 
    status:     bool
#            - - - - - - - - - - -            #  

class UserUpdatedRequest(BaseModel): 
    id:         UUID
    username:   Optional[str] = None
    email:      Optional[str] = None
    role:       Optional[str] = None
    balance:    Optional[float] = None