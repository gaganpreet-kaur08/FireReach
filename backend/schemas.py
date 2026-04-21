from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

# --- Tool 1: Company Discovery ---
class CompanyProfile(BaseModel):
    company: str
    news: str
    reason: str
    intent_score: int
    intent_label: str

class FindCompaniesRequest(BaseModel):
    icp: str

class FindCompaniesResponse(BaseModel):
    companies: List[CompanyProfile]

# --- Tool 2: Contact Finder ---
class ContactProfile(BaseModel):
    name: str
    role: str
    email_guess: str
    priority: str

class FindContactsRequest(BaseModel):
    icp: str
    company_name: str
    company_news: str

class FindContactsResponse(BaseModel):
    contacts: List[ContactProfile]

# --- Tool 3: Outreach Sender ---
class GenerateEmailRequest(BaseModel):
    icp: str
    company_name: str
    company_news: str
    contact_name: str
    contact_role: str

class EmailPreview(BaseModel):
    subject: str
    message: str

class GenerateEmailResponse(BaseModel):
    email_preview: EmailPreview

# --- Step 8: Send Action ---
class SendEmailRequest(BaseModel):
    decision: str # Yes, Edit, Cancel
    icp: str
    company: str
    contact_name: str
    contact_role: str
    email: str
    subject: str
    message: str
    intent_score: int
    intent_label: str

class DBRecord(BaseModel):
    icp: str
    company: str
    contact_name: str
    contact_role: str
    email: str
    subject: str
    message: str
    intent_score: int
    intent_label: str
    status: str
    source: str = "ai-generated"
    created_at: str
    opened: bool = False
    replied: bool = False

class SendEmailResponse(BaseModel):
    db_record: Optional[DBRecord] = None

# --- Export ---
class ExportData(BaseModel):
    date: str
    company: str
    contact: str
    email: str
    subject: str
    status: str
    intent_score: str

class ExportResponse(BaseModel):
    export_data: List[ExportData]
