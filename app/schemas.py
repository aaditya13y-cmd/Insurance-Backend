from pydantic import BaseModel, Field, EmailStr,field_validator
from typing import Optional
from datetime import date, datetime
from decimal import Decimal


class UserBase(BaseModel):
    email: EmailStr
    role: str=Field(default='customer',pattern='^(customer|admin|agent)$')

class UserCreate(UserBase):
    password: str = Field(min_length=8)
    @field_validator('password')
    @classmethod
    def validate_password(cls, v):
        if not any(c.isupper() for c in v):
            raise ValueError('Password must contain uppercase letter')
        if not any(c.islower() for c in v):
            raise ValueError('Password must contain lowercase letter')
        if not any(c.isdigit() for c in v):
            raise ValueError('Password must contain digit')
        return v

class Userlogin(BaseModel):
    email: EmailStr
    password: str

class UserResponse(UserBase):
    id: int

    created_at: datetime

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str
    token_type: str = "bearer"

class TokenData(BaseModel):
    user_id:int
    role:str







class PolicyBase(BaseModel):
    @field_validator
    @classmethod
    def vaildate_dates(cls,v,info):

        if 'start_date' in info.data and v<=info.data['start_date']:
            raise ValueError('end_date must be afetr start_date')
        return v
    

class PolicyCreate(PolicyBase):
    customer_id:int=Field(gt=0)


class PolicyUpdate(BaseModel):
    policy_type:Optional[str]=Field(None,pattern='^(health|life|auto|home)$')
    premium_amount:Optional[Decimal]=Field(None,gt=0)
    coverage_amount:Optional[Decimal]=Field(None,gt=0)
    start_date:Optional[date]=None
    end_date:Optional[date]=None
    status:Optional[str]=Field(None,pattern='^(active|expired|cancelled)$')
    metdata:Optional[dict]=None

class PolicyResponse(PolicyBase):
    id:int
    policy_number:str
    customer_id:int
    status:str
    created_at:datetime
    updated_at:datetime
    class config:
        from_attributes=True

class PolicyWithCustomer(PolicyResponse):
    customer:UserResponse
    
    



