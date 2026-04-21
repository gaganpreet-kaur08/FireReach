from fastapi import APIRouter, HTTPException, Request
from schemas import (
    FindCompaniesRequest, FindCompaniesResponse,
    FindContactsRequest, FindContactsResponse,
    GenerateEmailRequest, GenerateEmailResponse,
    SendEmailRequest, SendEmailResponse,
    ExportResponse, ExportData
)
from tools.company_discovery_tool import tool_discover_companies
from tools.contact_finder_tool import tool_find_contacts
from tools.outreach_sender import tool_generate_email, tool_send_email_action
import os

router = APIRouter()

@router.post("/find_companies", response_model=FindCompaniesResponse)
async def api_find_companies(request: FindCompaniesRequest):
    if not os.getenv("GROQ_API_KEY"):
        raise HTTPException(status_code=500, detail="GROQ_API_KEY not set.")
    try:
        return await tool_discover_companies(request.icp)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/find_contacts", response_model=FindContactsResponse)
async def api_find_contacts(request: FindContactsRequest):
    try:
        return await tool_find_contacts(request.icp, request.company_name, request.company_news)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/generate_email", response_model=GenerateEmailResponse)
async def api_generate_email(request: GenerateEmailRequest):
    try:
        return await tool_generate_email(
            icp=request.icp,
            company_name=request.company_name,
            company_news=request.company_news,
            contact_name=request.contact_name,
            contact_role=request.contact_role
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/send_email", response_model=SendEmailResponse)
async def api_send_email(request_data: SendEmailRequest, req: Request):
    try:
        db_record = await tool_send_email_action(
            decision=request_data.decision, 
            icp=request_data.icp,
            company=request_data.company,
            contact_name=request_data.contact_name,
            contact_role=request_data.contact_role,
            email=request_data.email, 
            subject=request_data.subject, 
            message=request_data.message,
            intent_score=request_data.intent_score,
            intent_label=request_data.intent_label
        )
        
        # Save to DB if Yes
        if "sent" in db_record.status or "approved" in db_record.status:
            db_dict = db_record.model_dump()
            await req.app.mongodb["outreach_history"].insert_one(db_dict)
            
        return SendEmailResponse(db_record=db_record)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/export", response_model=ExportResponse)
async def api_export(req: Request):
    try:
        records = await req.app.mongodb["outreach_history"].find().to_list(1000)
        export_list = []
        for r in records:
            export_list.append(ExportData(
                date=r.get("created_at", ""),
                company=r.get("company", ""),
                contact=f"{r.get('contact_name','')} ({r.get('contact_role','')})",
                email=r.get("email", ""),
                subject=r.get("subject", ""),
                status=r.get("status", ""),
                intent_score=str(r.get("intent_score", ""))
            ))
        return ExportResponse(export_data=export_list)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
