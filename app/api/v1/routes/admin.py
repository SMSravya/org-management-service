from fastapi import APIRouter, Depends, status
from app.models.schemas import AdminLogin, Token
from app.services.auth_service import AuthService
from app.core.database import Database

router = APIRouter(prefix="/admin", tags=["Authentication"])

def get_auth_service() -> AuthService:
    """Dependency to get auth service instance"""
    master_db = Database.get_master_db()
    return AuthService(master_db)

@router.post(
    "/login",
    response_model=Token,
    status_code=status.HTTP_200_OK,
    summary="Admin login",
    description="Authenticate admin user and receive JWT token"
)
async def admin_login(
    login_data: AdminLogin,
    service: AuthService = Depends(get_auth_service)
):
    """
    Admin login endpoint:
    - **email**: Admin email address
    - **password**: Admin password
    
    Returns JWT access token containing:
    - Admin identification
    - Organization identifier
    - Email address
    
    Use this token in the Authorization header for protected endpoints:
    `Authorization: Bearer <token>`
    """
    return await service.login_admin(login_data)
