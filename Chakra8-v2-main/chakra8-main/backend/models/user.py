from pydantic import BaseModel, Field, EmailStr
from datetime import datetime
from typing import List, Optional
import uuid

class ModuleProgress(BaseModel):
    moduleId: int
    viewedAt: datetime = Field(default_factory=datetime.utcnow)
    engagementScore: int = 0

class User(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    email: EmailStr
    college: str
    year: str
    registeredAt: datetime = Field(default_factory=datetime.utcnow)
    isActive: bool = True
    moduleProgress: List[ModuleProgress] = []

class UserCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    email: EmailStr
    college: str = Field(..., min_length=2, max_length=200)
    year: str

class UserResponse(BaseModel):
    success: bool
    user: Optional[User] = None
    message: str = ""