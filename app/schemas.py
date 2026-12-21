from datetime import datetime
from typing import Optional

from pydantic import EmailStr, Field
from sqlmodel import SQLModel

from app.models import LeadStatus


class LeadCreate(SQLModel):
    name: str = Field(min_length=1, max_length=120)
    email: EmailStr
    company: Optional[str] = Field(default=None, max_length=120)
    source: Optional[str] = Field(default=None, max_length=80)
    notes: Optional[str] = Field(default=None, max_length=2000)
    qualification_score: int = Field(default=0, ge=0, le=100)


class LeadUpdate(SQLModel):
    name: Optional[str] = Field(default=None, min_length=1, max_length=120)
    email: Optional[EmailStr] = None
    company: Optional[str] = Field(default=None, max_length=120)
    source: Optional[str] = Field(default=None, max_length=80)
    notes: Optional[str] = Field(default=None, max_length=2000)
    status: Optional[LeadStatus] = None
    qualification_score: Optional[int] = Field(default=None, ge=0, le=100)


class LeadRead(SQLModel):
    id: int
    name: str
    email: str
    company: Optional[str]
    source: Optional[str]
    notes: Optional[str]
    status: LeadStatus
    qualification_score: int
    created_at: datetime
    updated_at: datetime
