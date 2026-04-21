from fastapi import APIRouter, HTTPException, Request
from models.campaign import CampaignCreate, CampaignUpdate, CampaignDB, CampaignResponse
from datetime import datetime
from bson import ObjectId

router = APIRouter()

def map_mongo_to_campaign(doc: dict) -> CampaignResponse:
    doc["id"] = str(doc["_id"])
    return CampaignResponse(**doc)

@router.post("/", response_model=CampaignResponse)
async def create_campaign(campaign_in: CampaignCreate, req: Request):
    doc = {
        "icp": campaign_in.icp,
        "companies": [],
        "selected_company": None,
        "contacts": [],
        "selected_contact": None,
        "email_subject": None,
        "email_body": None,
        "status": "created",
        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow()
    }
    result = await req.app.mongodb["campaigns"].insert_one(doc)
    doc["_id"] = result.inserted_id
    return map_mongo_to_campaign(doc)

@router.get("/", response_model=list[CampaignResponse])
async def list_campaigns(req: Request):
    cursor = req.app.mongodb["campaigns"].find().sort("updated_at", -1)
    campaigns = await cursor.to_list(length=100)
    return [map_mongo_to_campaign(c) for c in campaigns]

@router.get("/{campaign_id}", response_model=CampaignResponse)
async def get_campaign(campaign_id: str, req: Request):
    try:
        obj_id = ObjectId(campaign_id)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid ID")
    
    doc = await req.app.mongodb["campaigns"].find_one({"_id": obj_id})
    if not doc:
        raise HTTPException(status_code=404, detail="Campaign not found")
    return map_mongo_to_campaign(doc)

@router.put("/{campaign_id}", response_model=CampaignResponse)
async def update_campaign(campaign_id: str, campaign_in: CampaignUpdate, req: Request):
    try:
        obj_id = ObjectId(campaign_id)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid ID")
    
    update_data = campaign_in.model_dump(exclude_unset=True)
    update_data["updated_at"] = datetime.utcnow()
    
    result = await req.app.mongodb["campaigns"].update_one(
        {"_id": obj_id},
        {"$set": update_data}
    )
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Campaign not found")
    
    doc = await req.app.mongodb["campaigns"].find_one({"_id": obj_id})
    return map_mongo_to_campaign(doc)
