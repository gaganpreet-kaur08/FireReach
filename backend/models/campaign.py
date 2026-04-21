from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

class CampaignCreate(BaseModel):
    icp: str

class CampaignCompany(BaseModel):
    company: str
    news: str
    reason: str
    intent_score: int
    intent_label: str

class CampaignContact(BaseModel):
    name: str
    role: str
    email_guess: str
    priority: str

class CampaignUpdate(BaseModel):
    selected_company: Optional[CampaignCompany] = None
    companies: Optional[List[CampaignCompany]] = None
    selected_contact: Optional[CampaignContact] = None
    contacts: Optional[List[CampaignContact]] = None
    email_subject: Optional[str] = None
    email_body: Optional[str] = None
    status: Optional[str] = None # e.g. "companies_found", "contacts_found", "email_generated", "sent"

class CampaignDB(BaseModel):
    id: str = Field(alias="_id")
    icp: str
    companies: List[CampaignCompany] = []
    selected_company: Optional[CampaignCompany] = None
    contacts: List[CampaignContact] = []
    selected_contact: Optional[CampaignContact] = None
    email_subject: Optional[str] = None
    email_body: Optional[str] = None
    status: str = "created"
    created_at: datetime
    updated_at: datetime

class CampaignResponse(BaseModel):
    id: str
    icp: str
    status: str
    created_at: datetime
    updated_at: datetime
    companies: List[CampaignCompany] = []
    selected_company: Optional[CampaignCompany] = None
    contacts: List[CampaignContact] = []
    selected_contact: Optional[CampaignContact] = None
    email_subject: Optional[str] = None
    email_body: Optional[str] = None
