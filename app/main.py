from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.database import connect_to_mongo, close_mongo_connection, Database
from app.api.v1.routes import organization, admin
from app.repositories.organization_repository import OrganizationRepository
from contextlib import asynccontextmanager
import os

@asynccontextmanager
async def lifespan(app: FastAPI):
    '''Lifespan event handler for startup and shutdown'''
    # Startup
    await connect_to_mongo()
    
    # Create indexes for better performance
    master_db = Database.get_master_db()
    repo = OrganizationRepository(master_db)
    await repo.create_indexes()
    print('✅ Database indexes created')
    
    yield
    
    # Shutdown
    await close_mongo_connection()

# Initialize FastAPI app
app = FastAPI(
    title='Organization Management Service',
    description='Multi-tenant organization management system with dynamic collection creation',
    version='1.0.0',
    lifespan=lifespan,
    docs_url='/docs',
    redoc_url='/redoc'
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)

# Include routers
app.include_router(organization.router, prefix='/api/v1')
app.include_router(admin.router, prefix='/api/v1')

@app.get('/', tags=['Health'])
async def root():
    '''Health check endpoint'''
    return {
        'status': 'healthy',
        'service': 'Organization Management Service',
        'version': '1.0.0',
        'docs': '/docs'
    }

@app.get('/health', tags=['Health'])
async def health_check():
    '''Detailed health check'''
    try:
        db_client = Database.get_client()
        await db_client.admin.command('ping')
        db_status = 'connected'
    except Exception as e:
        db_status = f'disconnected: {str(e)}'
    
    return {
        'status': 'healthy',
        'database': db_status
    }
