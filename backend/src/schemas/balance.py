from uuid import UUID
from pydantic import BaseModel, Field

class Balance(BaseModel):
    user_id:    UUID
    
class BalanceUpdateRequest(Balance):
    amount:     float = Field(..., ge=0, description="Amount must be a non-negative number") 

class BalanceUpdateResponse(Balance):
    balance:     float = Field(..., ge=0, description="Amount must be a non-negative number") 

class BalanceGetRequest(Balance): 
    pass

class BalanceGetResponse(BaseModel): 
    balance:     float = Field(..., ge=0, description="Amount must be a non-negative number") 

class BalanceCheckRequest(Balance):
    amount:     float = Field(..., ge=0, description="Amount must be a non-negative number") 

class BalanceCheckResponse(Balance): 
    can_proceed:     bool
    balance:         float = Field(..., ge=0, description="Amount must be a non-negative number") 