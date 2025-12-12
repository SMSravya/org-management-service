from motor.motor_asyncio import AsyncIOMotorClient
from app.config import get_settings

settings = get_settings()

class Database:
    client: AsyncIOMotorClient = None
    
    @classmethod
    def get_client(cls) -> AsyncIOMotorClient:
        return cls.client
    
    @classmethod
    def get_master_db(cls):
        if cls.client is None:
            raise Exception("Database client is not initialized. Call connect_to_mongo() first.")
        return cls.client[settings.master_db_name]

db = Database()

async def connect_to_mongo():
    '''Connect to MongoDB on startup'''
    Database.client = AsyncIOMotorClient(settings.mongodb_url)
    try:
        await Database.client.admin.command('ping')
        print("✅ Successfully connected to MongoDB!")
    except Exception as e:
        print(f"❌ Error connecting to MongoDB: {e}")
        raise

async def close_mongo_connection():
    '''Close MongoDB connection on shutdown'''
    if Database.client:
        Database.client.close()
        print("🔌 MongoDB connection closed")
