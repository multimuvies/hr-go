from uuid import UUID
from fastapi import Query
from typing import Optional, List
from pydantic import BaseModel

class RoleCreate(BaseModel):
    name:       str

class ShowRoleResponse(BaseModel):
    id:     UUID
    name:   str

class ShowRolesResponse(BaseModel): 
    roles:  List[ShowRoleResponse]

class ShowRoleRequest(BaseModel):
    id:     Optional[str] = None
    name:   Optional[str] = None