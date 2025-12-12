from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase
from app.repositories.organization_repository import OrganizationRepository
from app.models.schemas import OrganizationCreate, OrganizationUpdate, OrganizationResponse
from app.core.security import get_password_hash
from fastapi import HTTPException, status
from typing import Optional, Dict, Any, List
from datetime import datetime
import re

class OrganizationService:
    """Business logic for organization management"""
    
    def __init__(self, db_client: AsyncIOMotorClient, master_db: AsyncIOMotorDatabase):
        self.db_client = db_client
        self.master_db = master_db
        self.repository = OrganizationRepository(master_db)
    
    def _generate_collection_name(self, organization_name: str) -> str:
        """Generate collection name from organization name"""
        # Convert to lowercase and replace spaces/special chars with underscore
        clean_name = re.sub(r'[^a-zA-Z0-9]', '_', organization_name.lower())
        return f"org_{clean_name}"
    
    async def create_organization(self, org_data: OrganizationCreate) -> OrganizationResponse:
        """Create new organization with dynamic collection"""
        
        # 1. Validate organization name doesn't exist
        existing_org = await self.repository.find_by_name(org_data.organization_name)
        if existing_org:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Organization name already exists"
            )
        
        # 2. Validate admin email doesn't exist
        existing_email = await self.repository.find_by_email(org_data.email)
        if existing_email:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Admin email already registered"
            )
        
        # 3. Generate collection name
        collection_name = self._generate_collection_name(org_data.organization_name)
        
        # 4. Create dynamic collection for the organization
        org_collection = self.master_db[collection_name]
        
        # Initialize collection with a basic schema/document (optional but good practice)
        await org_collection.insert_one({
            "type": "metadata",
            "organization_name": org_data.organization_name,
            "created_at": datetime.utcnow(),
            "description": "Organization-specific data collection"
        })
        
        # Create index for tenant isolation
        await org_collection.create_index("type")
        
        # 5. Hash admin password
        hashed_password = get_password_hash(org_data.password)
        
        # 6. Store organization metadata in master database
        org_document = {
            "organization_name": org_data.organization_name,
            "collection_name": collection_name,
            "admin_email": org_data.email,
            "admin_password": hashed_password,
            "connection_details": {
                "database": self.master_db.name,
                "collection": collection_name
            },
            "status": "active"
        }
        
        org_id = await self.repository.create(org_document)
        
        # 7. Return response
        return OrganizationResponse(
            organization_id=org_id,
            organization_name=org_data.organization_name,
            collection_name=collection_name,
            admin_email=org_data.email,
            created_at=datetime.utcnow()
        )
    
    async def get_organization(self, organization_name: str) -> OrganizationResponse:
        """Get organization details by name"""
        
        org = await self.repository.find_by_name(organization_name)
        
        if not org:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Organization not found"
            )
        
        return OrganizationResponse(
            organization_id=str(org["_id"]),
            organization_name=org["organization_name"],
            collection_name=org["collection_name"],
            admin_email=org["admin_email"],
            created_at=org.get("created_at", datetime.utcnow())
        )
    
    async def update_organization(
        self, 
        old_name: str, 
        update_data: OrganizationUpdate,
        authenticated_org_id: str
    ) -> OrganizationResponse:
        """Update organization - creates new collection and migrates data"""
        
        # 1. Verify organization exists
        org = await self.repository.find_by_name(old_name)
        if not org:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Organization not found"
            )
        
        # 2. Verify authenticated user owns this organization
        if str(org["_id"]) != authenticated_org_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to update this organization"
            )
        
        # 3. Check if new name already exists (if name is being changed)
        if update_data.organization_name != old_name:
            existing = await self.repository.find_by_name(update_data.organization_name)
            if existing:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="New organization name already exists"
                )
        
        # 4. Generate new collection name
        new_collection_name = self._generate_collection_name(update_data.organization_name)
        old_collection_name = org["collection_name"]
        
        # 5. Create new collection
        new_collection = self.master_db[new_collection_name]
        
        # 6. Migrate data from old collection to new collection
        old_collection = self.master_db[old_collection_name]
        
        # Copy all documents
        async for document in old_collection.find():
            await new_collection.insert_one(document)
        
        # 7. Hash new password if provided
        hashed_password = get_password_hash(update_data.password)
        
        # 8. Update organization metadata
        update_doc = {
            "organization_name": update_data.organization_name,
            "collection_name": new_collection_name,
            "admin_email": update_data.email,
            "admin_password": hashed_password,
            "connection_details": {
                "database": self.master_db.name,
                "collection": new_collection_name
            }
        }
        
        await self.repository.update(old_name, update_doc)
        
        # 9. Drop old collection
        await old_collection.drop()
        
        # 10. Return updated organization
        updated_org = await self.repository.find_by_name(update_data.organization_name)
        
        return OrganizationResponse(
            organization_id=str(updated_org["_id"]),
            organization_name=updated_org["organization_name"],
            collection_name=updated_org["collection_name"],
            admin_email=updated_org["admin_email"],
            created_at=updated_org.get("created_at", datetime.utcnow())
        )
    
    async def delete_organization(
        self, 
        organization_name: str,
        authenticated_org_id: str
    ) -> Dict[str, str]:
        """Delete organization and its collection"""
        
        # 1. Verify organization exists
        org = await self.repository.find_by_name(organization_name)
        if not org:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Organization not found"
            )
        
        # 2. Verify authenticated user owns this organization
        if str(org["_id"]) != authenticated_org_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to delete this organization"
            )
        
        # 3. Drop the organization's collection
        collection_name = org["collection_name"]
        await self.master_db[collection_name].drop()
        
        # 4. Delete organization record from master database
        await self.repository.delete(organization_name)
        
        return {
            "message": f"Organization '{organization_name}' and its data deleted successfully"
        }
