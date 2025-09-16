from __future__ import annotations
from typing import Optional, Literal
from uuid import UUID, uuid4
from datetime import date, datetime
from pydantic import BaseModel, Field

Species = Literal["dog", "cat", "bird", "reptile", "other"]

class PetBase(BaseModel):
    name: str = Field(..., description="Pet name", json_schema_extra={"example": "Mochi"})
    species: Species = Field(..., description="Species", json_schema_extra={"example": "cat"})
    birth_date: Optional[date] = Field(None, description="YYYY-MM-DD")
    owner_id: UUID = Field(..., description="Owner ID this pet belongs to")

class PetCreate(PetBase):
    pass

class PetUpdate(BaseModel):
    name: Optional[str] = None
    species: Optional[Species] = None
    birth_date: Optional[date] = None
    owner_id: Optional[UUID] = None

class PetRead(PetBase):
    id: UUID = Field(default_factory=uuid4, description="Server-generated Pet ID")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
