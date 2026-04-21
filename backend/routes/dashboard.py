from fastapi import APIRouter, Request
from models.dashboard import DashboardStats

router = APIRouter()

@router.get("/stats", response_model=DashboardStats)
async def get_dashboard_stats(req: Request):
    db = req.app.mongodb
    
    # Simple aggregates
    # For now, we assume "companies found" is the sum of companies in all campaigns
    # Or simply we count outreach history records. Let's count outreach_history stats.
    # Total companies found can be counted if we look at campaign data.
    
    # 1. Total campaigns
    total_campaigns = await db["campaigns"].count_documents({})
    
    # 2. Total companies found: sum of length of companies array in campaigns
    pipeline_companies = [
        {"$project": {"num_companies": {"$size": {"$ifNull": ["$companies", []]}}}},
        {"$group": {"_id": None, "total": {"$sum": "$num_companies"}}}
    ]
    cursor = db["campaigns"].aggregate(pipeline_companies)
    res = await cursor.to_list(length=1)
    total_companies_found = res[0]["total"] if res else 0

    # 3. Emails generated / sent based on outreach history
    total_emails_generated = await db["outreach_history"].count_documents({})
    total_emails_sent = await db["outreach_history"].count_documents({"status": {"$in": ["sent", "approved"]}})
    
    conversion_rate = 0.0
    if total_companies_found > 0:
        conversion_rate = (total_emails_sent / total_companies_found) * 100
        
    return DashboardStats(
        total_companies_found=total_companies_found,
        total_emails_generated=total_emails_generated,
        total_emails_sent=total_emails_sent,
        conversion_rate=conversion_rate
    )
