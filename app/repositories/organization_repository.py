from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase
from typing import Optional, Dict, Any
from datetime import datetime
from bson import ObjectId

class OrganizationRepository:
    """Handles all database operations for organizations"""
    
    def __init__(self, master_db: AsyncIOMotorDatabase):
        self.master_db = master_db
        self.organizations_collection = master_db["organizations"]
    
    async def find_by_name(self, organization_name: str) -> Optional[Dict[str, Any]]:
        """Find organization by name"""
        return await self.organizations_collection.find_one(
            {"organization_name": organization_name}
        )
    
    async def find_by_email(self, email: str) -> Optional[Dict[str, Any]]:
        """Find organization by admin email"""
        return await self.organizations_collection.find_one(
            {"admin_email": email}
        )
    
    async def find_by_id(self, org_id: str) -> Optional[Dict[str, Any]]:
        """Find organization by ID"""
        try:
            return await self.organizations_collection.find_one(
                {"_id": ObjectId(org_id)}
            )
        except:
            return None
    
    async def create(self, org_data: Dict[str, Any]) -> str:
        """Create new organization record"""
        org_data["created_at"] = datetime.utcnow()
        org_data["updated_at"] = datetime.utcnow()
        
        result = await self.organizations_collection.insert_one(org_data)
        return str(result.inserted_id)
    
    async def update(self, organization_name: str, update_data: Dict[str, Any]) -> bool:
        """Update organization record"""
        update_data["updated_at"] = datetime.utcnow()
        
        result = await self.organizations_collection.update_one(
            {"organization_name": organization_name},
            {"$set": update_data}
        )
        return result.modified_count > 0
    
    async def delete(self, organization_name: str) -> bool:
        """Delete organization record"""
        result = await self.organizations_collection.delete_one(
            {"organization_name": organization_name}
        )
        return result.deleted_count > 0
    
    async def create_indexes(self):
        """Create necessary indexes for performance"""
        await self.organizations_collection.create_index("organization_name", unique=True)
        await self.organizations_collection.create_index("admin_email", unique=True)
