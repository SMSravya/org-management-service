from fastapi import APIRouter, Depends, HTTPException, status, Query
from app.models.schemas import (
    OrganizationCreate, 
    OrganizationResponse, 
    OrganizationUpdate
)
from app.services.organization_service import OrganizationService
from app.core.database import Database
from app.api.v1.dependencies import get_current_admin
from typing import Dict

router = APIRouter(prefix="/org", tags=["Organizations"])

def get_organization_service() -> OrganizationService:
    """Dependency to get organization service instance"""
    db_client = Database.get_client()
    master_db = Database.get_master_db()
    return OrganizationService(db_client, master_db)

@router.post(
    "/create",
    response_model=OrganizationResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new organization",
    description="Creates a new organization with a dedicated collection and admin user"
)
async def create_organization(
    org_data: OrganizationCreate,
    service: OrganizationService = Depends(get_organization_service)
):
    """
    Create a new organization:
    - **organization_name**: Unique name for the organization
    - **email**: Admin email address
    - **password**: Admin password (min 8 characters)
    
    Returns organization details including the dynamically created collection name.
    """
    return await service.create_organization(org_data)

@router.get(
    "/get",
    response_model=OrganizationResponse,
    summary="Get organization details",
    description="Retrieve organization information by name"
)
async def get_organization(
    organization_name: str = Query(..., description="Name of the organization"),
    service: OrganizationService = Depends(get_organization_service)
):
    """
    Get organization details:
    - **organization_name**: Name of the organization to retrieve
    
    Returns complete organization metadata.
    """
    return await service.get_organization(organization_name)

@router.put(
    "/update",
    response_model=OrganizationResponse,
    summary="Update organization",
    description="Update organization details and migrate to new collection if name changes"
)
async def update_organization(
    old_organization_name: str = Query(..., description="Current organization name"),
    update_data: OrganizationUpdate = ...,
    current_admin: Dict = Depends(get_current_admin),
    service: OrganizationService = Depends(get_organization_service)
):
    """
    Update organization (requires authentication):
    - **old_organization_name**: Current name of the organization
    - **organization_name**: New organization name
    - **email**: New admin email
    - **password**: New admin password
    
    Creates new collection and migrates data if name changes.
    Only the authenticated admin of the organization can update it.
    """
    return await service.update_organization(
        old_name=old_organization_name,
        update_data=update_data,
        authenticated_org_id=current_admin["organization_id"]
    )

@router.delete(
    "/delete",
    summary="Delete organization",
    description="Delete organization and all its data"
)
async def delete_organization(
    organization_name: str = Query(..., description="Name of the organization to delete"),
    current_admin: Dict = Depends(get_current_admin),
    service: OrganizationService = Depends(get_organization_service)
):
    """
    Delete organization (requires authentication):
    - **organization_name**: Name of the organization to delete
    
    Permanently deletes the organization, its collection, and all data.
    Only the authenticated admin of the organization can delete it.
    """
    return await service.delete_organization(
        organization_name=organization_name,
        authenticated_org_id=current_admin["organization_id"]
    )
