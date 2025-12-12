from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime

class OrganizationCreate(BaseModel):
    organization_name: str = Field(..., min_length=3, max_length=100)
    email: EmailStr
    password: str = Field(..., min_length=8)

class OrganizationUpdate(BaseModel):
    organization_name: str
    email: EmailStr
    password: str = Field(..., min_length=8)

class OrganizationResponse(BaseModel):
    organization_id: str
    organization_name: str
    collection_name: str
    admin_email: str
    created_at: datetime
    
    class Config:
        from_attributes = True

class AdminLogin(BaseModel):
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class TokenData(BaseModel):
    admin_id: str
    organization_id: str
    email: str
