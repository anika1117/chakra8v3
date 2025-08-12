from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, Dict, Any
import uuid

class Analytics(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    eventType: str  # 'page_view', 'registration', 'module_click', 'module_view'
    page: Optional[str] = None
    userId: Optional[str] = None
    moduleId: Optional[int] = None
    metadata: Dict[str, Any] = {}
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    userAgent: Optional[str] = None
    ipAddress: Optional[str] = None

class AnalyticsCreate(BaseModel):
    eventType: str
    page: Optional[str] = None
    userId: Optional[str] = None
    moduleId: Optional[int] = None
    metadata: Dict[str, Any] = {}
    userAgent: Optional[str] = None

class ModuleTracking(BaseModel):
    userId: str
    moduleId: int
    action: str  # 'view', 'click', 'hover', 'engage'
    timestamp: datetime = Field(default_factory=datetime.utcnow)

class PlatformStats(BaseModel):
    totalUsers: int
    totalRegistrations: int
    moduleViews: Dict[str, int]
    recentActivity: Dict[str, int]
    popularModules: list