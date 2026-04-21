from pydantic import BaseModel
from typing import Optional

class DashboardStats(BaseModel):
    total_companies_found: int
    total_emails_generated: int
    total_emails_sent: int
    conversion_rate: float
