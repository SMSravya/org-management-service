from motor.motor_asyncio import AsyncIOMotorDatabase
from app.repositories.organization_repository import OrganizationRepository
from app.models.schemas import AdminLogin, Token
from app.core.security import verify_password, create_access_token
from app.config import get_settings
from fastapi import HTTPException, status
from datetime import timedelta

settings = get_settings()

class AuthService:
    """Business logic for authentication"""
    
    def __init__(self, master_db: AsyncIOMotorDatabase):
        self.repository = OrganizationRepository(master_db)
    
    async def login_admin(self, login_data: AdminLogin) -> Token:
        """Authenticate admin and return JWT token"""
        
        # 1. Find organization by admin email
        org = await self.repository.find_by_email(login_data.email)
        
        if not org:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid credentials",
                headers={"WWW-Authenticate": "Bearer"}
            )
        
        # 2. Verify password
        if not verify_password(login_data.password, org["admin_password"]):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid credentials",
                headers={"WWW-Authenticate": "Bearer"}
            )
        
        # 3. Create JWT token with admin and organization info
        token_data = {
            "admin_id": str(org["_id"]),
            "organization_id": str(org["_id"]),
            "email": org["admin_email"],
            "organization_name": org["organization_name"]
        }
        
        access_token_expires = timedelta(minutes=settings.access_token_expire_minutes)
        access_token = create_access_token(
            data=token_data,
            expires_delta=access_token_expires
        )
        
        return Token(access_token=access_token, token_type="bearer")
