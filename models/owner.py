from __future__ import annotations

from typing import Optional
from uuid import UUID, uuid4
from datetime import datetime
from pydantic import BaseModel, Field, EmailStr


class OwnerBase(BaseModel):
    name: str = Field(..., description="Owner's full name", json_schema_extra={"example": "Alice"})
    email: EmailStr = Field(..., description="Contact email", json_schema_extra={"example": "alice@example.com"})
    phone: Optional[str] = Field(None, description="Phone", json_schema_extra={"example": "+1-212-555-0199"})

class OwnerCreate(OwnerBase):
    pass

class OwnerUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None

class OwnerRead(OwnerBase):
    id: UUID = Field(default_factory=uuid4, description="Server-generated Owner ID")
    created_at: datetime = Field(default_factory=datetime.utcnow, description="Created (UTC)")
    updated_at: datetime = Field(default_factory=datetime.utcnow, description="Updated (UTC)")
