from motor.motor_asyncio import AsyncIOMotorClient
from typing import List, Optional
import os
from models.user import User, UserCreate
from models.module import Module, MODULES_DATA
from models.analytics import Analytics, AnalyticsCreate, PlatformStats
import logging

logger = logging.getLogger(__name__)

class DatabaseService:
    def __init__(self, mongo_url: str, db_name: str):
        self.client = AsyncIOMotorClient(mongo_url)
        self.db = self.client[db_name]
        self.users_collection = self.db.users
        self.analytics_collection = self.db.analytics
        self.modules_collection = self.db.modules

    async def init_database(self):
        """Initialize database with module data"""
        try:
            # Check if modules are already seeded
            existing_modules = await self.modules_collection.count_documents({})
            if existing_modules == 0:
                # Insert module data
                modules_to_insert = [Module(**module_data).dict() for module_data in MODULES_DATA]
                await self.modules_collection.insert_many(modules_to_insert)
                logger.info("Database initialized with module data")
            
            # Create indexes
            await self.users_collection.create_index("email", unique=True)
            await self.analytics_collection.create_index("eventType")
            await self.analytics_collection.create_index("timestamp")
            
        except Exception as e:
            logger.error(f"Error initializing database: {e}")

    # User operations
    async def create_user(self, user_data: UserCreate) -> dict:
        try:
            # Check if user already exists
            existing_user = await self.users_collection.find_one({"email": user_data.email})
            if existing_user:
                return {"success": False, "message": "User with this email already exists"}
            
            user = User(**user_data.dict())
            result = await self.users_collection.insert_one(user.dict())
            
            if result.inserted_id:
                # Log registration analytics
                await self.create_analytics({
                    "eventType": "registration",
                    "userId": user.id,
                    "metadata": {"college": user.college, "year": user.year}
                })
                
                return {"success": True, "user": user, "message": "Registration successful"}
            else:
                return {"success": False, "message": "Failed to create user"}
                
        except Exception as e:
            logger.error(f"Error creating user: {e}")
            return {"success": False, "message": "Registration failed"}

    async def get_users(self, limit: int = 100) -> List[User]:
        try:
            cursor = self.users_collection.find().limit(limit)
            users = await cursor.to_list(length=limit)
            return [User(**user) for user in users]
        except Exception as e:
            logger.error(f"Error getting users: {e}")
            return []

    async def get_user_by_id(self, user_id: str) -> Optional[User]:
        try:
            user = await self.users_collection.find_one({"id": user_id})
            return User(**user) if user else None
        except Exception as e:
            logger.error(f"Error getting user by ID: {e}")
            return None

    # Module operations
    async def get_modules(self) -> List[Module]:
        try:
            cursor = self.modules_collection.find({"isActive": True})
            modules = await cursor.to_list(length=None)
            return [Module(**module) for module in modules]
        except Exception as e:
            logger.error(f"Error getting modules: {e}")
            return []

    async def get_module_by_id(self, module_id: int) -> Optional[Module]:
        try:
            module = await self.modules_collection.find_one({"id": module_id, "isActive": True})
            return Module(**module) if module else None
        except Exception as e:
            logger.error(f"Error getting module by ID: {e}")
            return None

    # Analytics operations
    async def create_analytics(self, analytics_data: dict) -> bool:
        try:
            analytics = Analytics(**analytics_data)
            result = await self.analytics_collection.insert_one(analytics.dict())
            return bool(result.inserted_id)
        except Exception as e:
            logger.error(f"Error creating analytics: {e}")
            return False

    async def track_module_engagement(self, user_id: str, module_id: int, action: str) -> bool:
        try:
            # Update user's module progress
            await self.users_collection.update_one(
                {"id": user_id},
                {
                    "$push": {
                        "moduleProgress": {
                            "moduleId": module_id,
                            "viewedAt": "datetime.utcnow()",
                            "engagementScore": 1
                        }
                    }
                }
            )

            # Create analytics entry
            return await self.create_analytics({
                "eventType": "module_engagement",
                "userId": user_id,
                "moduleId": module_id,
                "metadata": {"action": action}
            })
        except Exception as e:
            logger.error(f"Error tracking module engagement: {e}")
            return False

    async def get_platform_stats(self) -> PlatformStats:
        try:
            # Get total users
            total_users = await self.users_collection.count_documents({})
            
            # Get registration stats
            total_registrations = await self.analytics_collection.count_documents({"eventType": "registration"})
            
            # Get module view stats
            module_views_pipeline = [
                {"$match": {"eventType": "module_engagement"}},
                {"$group": {"_id": "$moduleId", "views": {"$sum": 1}}},
                {"$sort": {"views": -1}}
            ]
            module_views_cursor = self.analytics_collection.aggregate(module_views_pipeline)
            module_views_list = await module_views_cursor.to_list(length=None)
            module_views = {str(item["_id"]): item["views"] for item in module_views_list}
            
            # Get recent activity (last 7 days)
            from datetime import datetime, timedelta
            week_ago = datetime.utcnow() - timedelta(days=7)
            recent_activity = await self.analytics_collection.count_documents({
                "timestamp": {"$gte": week_ago}
            })
            
            # Get popular modules
            popular_modules = [item["_id"] for item in module_views_list[:3]]
            
            return PlatformStats(
                totalUsers=total_users,
                totalRegistrations=total_registrations,
                moduleViews=module_views,
                recentActivity={"week": recent_activity},
                popularModules=popular_modules
            )
            
        except Exception as e:
            logger.error(f"Error getting platform stats: {e}")
            return PlatformStats(
                totalUsers=0,
                totalRegistrations=0,
                moduleViews={},
                recentActivity={},
                popularModules=[]
            )

# Global database instance
db_service = None

def get_database_service():
    return db_service

def init_database_service(mongo_url: str, db_name: str):
    global db_service
    db_service = DatabaseService(mongo_url, db_name)
    return db_service