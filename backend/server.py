from fastapi import FastAPI, APIRouter, HTTPException, Depends, Request
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import os
import logging
from pathlib import Path
from dotenv import load_dotenv
from typing import List

# Import models and services
from models.user import UserCreate, UserResponse, User
from models.module import Module
from models.analytics import AnalyticsCreate, ModuleTracking, PlatformStats
from services.database import init_database_service, get_database_service

# Setup
ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Database configuration
mongo_url = os.environ['MONGO_URL']
db_name = os.environ['DB_NAME']

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    logger.info("Starting Chakra8 Backend Server...")
    db_service = init_database_service(mongo_url, db_name)
    await db_service.init_database()
    logger.info("Database initialized successfully")
    yield
    # Shutdown
    logger.info("Shutting down Chakra8 Backend Server...")

# Create FastAPI app with lifespan
app = FastAPI(
    title="Chakra8 API",
    description="Backend API for Chakra8 - The 8-Module Student Chakravyuha",
    version="1.0.0",
    lifespan=lifespan
)

# Create router with /api prefix
api_router = APIRouter(prefix="/api")

# Helper function to get client IP
def get_client_ip(request: Request) -> str:
    x_forwarded_for = request.headers.get('x-forwarded-for')
    if x_forwarded_for:
        return x_forwarded_for.split(',')[0]
    return request.client.host

# User Management Endpoints
@api_router.post("/users/register", response_model=UserResponse)
async def register_user(user_data: UserCreate, request: Request):
    """Register a new user"""
    try:
        db_service = get_database_service()
        result = await db_service.create_user(user_data)
        
        if result["success"]:
            # Track registration analytics
            await db_service.create_analytics({
                "eventType": "registration",
                "userId": result["user"].id,
                "metadata": {
                    "college": user_data.college,
                    "year": user_data.year,
                    "timestamp": result["user"].registeredAt.isoformat()
                },
                "userAgent": request.headers.get("user-agent"),
                "ipAddress": get_client_ip(request)
            })
            
            logger.info(f"User registered successfully: {user_data.email}")
            return UserResponse(
                success=True,
                user=result["user"],
                message="Welcome to Chakra8! Your journey begins now."
            )
        else:
            logger.warning(f"Registration failed for {user_data.email}: {result['message']}")
            return UserResponse(
                success=False,
                message=result["message"]
            )
            
    except Exception as e:
        logger.error(f"Error in register_user: {e}")
        raise HTTPException(status_code=500, detail="Registration failed")

@api_router.get("/users", response_model=List[User])
async def get_users():
    """Get all registered users"""
    try:
        db_service = get_database_service()
        users = await db_service.get_users()
        return users
    except Exception as e:
        logger.error(f"Error in get_users: {e}")
        raise HTTPException(status_code=500, detail="Failed to fetch users")

@api_router.get("/users/{user_id}", response_model=User)
async def get_user(user_id: str):
    """Get specific user"""
    try:
        db_service = get_database_service()
        user = await db_service.get_user_by_id(user_id)
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        return user
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error in get_user: {e}")
        raise HTTPException(status_code=500, detail="Failed to fetch user")

# Module Management Endpoints
@api_router.get("/modules", response_model=List[Module])
async def get_modules():
    """Get all active modules"""
    try:
        db_service = get_database_service()
        modules = await db_service.get_modules()
        return modules
    except Exception as e:
        logger.error(f"Error in get_modules: {e}")
        raise HTTPException(status_code=500, detail="Failed to fetch modules")

@api_router.get("/modules/{module_id}", response_model=Module)
async def get_module(module_id: int):
    """Get specific module"""
    try:
        db_service = get_database_service()
        module = await db_service.get_module_by_id(module_id)
        if not module:
            raise HTTPException(status_code=404, detail="Module not found")
        return module
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error in get_module: {e}")
        raise HTTPException(status_code=500, detail="Failed to fetch module")

# Analytics and Tracking Endpoints
@api_router.post("/analytics/page-view")
async def track_page_view(analytics_data: AnalyticsCreate, request: Request):
    """Track page views"""
    try:
        db_service = get_database_service()
        
        analytics_dict = analytics_data.dict()
        analytics_dict["userAgent"] = request.headers.get("user-agent")
        analytics_dict["ipAddress"] = get_client_ip(request)
        
        success = await db_service.create_analytics(analytics_dict)
        
        if success:
            return {"success": True, "message": "Page view tracked"}
        else:
            return {"success": False, "message": "Failed to track page view"}
            
    except Exception as e:
        logger.error(f"Error in track_page_view: {e}")
        raise HTTPException(status_code=500, detail="Failed to track page view")

@api_router.post("/modules/{module_id}/track")
async def track_module_engagement(module_id: int, tracking_data: ModuleTracking, request: Request):
    """Track user engagement with modules"""
    try:
        db_service = get_database_service()
        
        # Track in analytics
        await db_service.create_analytics({
            "eventType": "module_engagement",
            "moduleId": module_id,
            "userId": tracking_data.userId,
            "metadata": {"action": tracking_data.action},
            "userAgent": request.headers.get("user-agent"),
            "ipAddress": get_client_ip(request)
        })
        
        # Update user module progress
        success = await db_service.track_module_engagement(
            tracking_data.userId, 
            module_id, 
            tracking_data.action
        )
        
        if success:
            return {"success": True, "message": "Module engagement tracked"}
        else:
            return {"success": False, "message": "Failed to track engagement"}
            
    except Exception as e:
        logger.error(f"Error in track_module_engagement: {e}")
        raise HTTPException(status_code=500, detail="Failed to track engagement")

@api_router.get("/analytics/stats", response_model=PlatformStats)
async def get_platform_stats():
    """Get platform statistics"""
    try:
        db_service = get_database_service()
        stats = await db_service.get_platform_stats()
        return stats
    except Exception as e:
        logger.error(f"Error in get_platform_stats: {e}")
        raise HTTPException(status_code=500, detail="Failed to fetch statistics")

# Health check endpoint
@api_router.get("/")
async def root():
    return {"message": "Chakra8 API is running", "status": "healthy"}

@api_router.get("/health")
async def health_check():
    """Health check endpoint"""
    try:
        db_service = get_database_service()
        # Test database connection
        await db_service.users_collection.count_documents({})
        return {"status": "healthy", "database": "connected"}
    except Exception as e:
        logger.error(f"Health check failed: {e}")
        return {"status": "unhealthy", "database": "disconnected", "error": str(e)}

# Include router
app.include_router(api_router)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)