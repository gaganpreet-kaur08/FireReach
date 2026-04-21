import os
import smtplib
from email.message import EmailMessage
from datetime import datetime, timezone
from llm_client import generate_structured_response
from schemas import GenerateEmailResponse, DBRecord

async def tool_generate_email(
    icp: str,
    company_name: str, 
    company_news: str,
    contact_name: str,
    contact_role: str
) -> GenerateEmailResponse:
    """
    Step 6 & 7: Generates personalized outreach email.
    """
    prompt = f"""
You are an elite outbound sales representative.
Your task is to write a highly personalized, compelling outreach email to:
Contact: {contact_name} ({contact_role}) at {company_name}

Context / Recent News: {company_news}
Value Proposition / Target: {icp}

Requirements:
- Must reference the recent news.
- Must align with ICP pain points.
- Must feel human and personalized.
- Keep concise (120-180 words).

Respond in JSON matching the GenerateEmailResponse schema which contains an `email_preview` object with `subject` and `message`.
"""

    return await generate_structured_response(
        prompt=prompt,
        response_schema=GenerateEmailResponse,
        model='llama-3.3-70b-versatile'
    )

async def tool_send_email_action(
    decision: str, 
    icp: str,
    company: str,
    contact_name: str,
    contact_role: str,
    email: str, 
    subject: str, 
    message: str,
    intent_score: int,
    intent_label: str
) -> DBRecord:
    """
    Step 8 & 9: Final Action simulator and DBRecord preparer.
    If 'Yes', status -> approved -> sent.
    """
    timestamp = datetime.now(timezone.utc).isoformat()
    status = "pending"
    
    if decision.lower() == 'yes':
        status = "approved"
        
        # Real SMTP Sending logic
        smtp_server = os.getenv("SMTP_SERVER")
        smtp_port = os.getenv("SMTP_PORT")
        smtp_user = os.getenv("SMTP_USERNAME")
        smtp_pass = os.getenv("SMTP_PASSWORD")
        sender_email = os.getenv("SENDER_EMAIL")
        
        if all([smtp_server, smtp_port, sender_email]):
            try:
                msg = EmailMessage()
                msg.set_content(message)
                msg['Subject'] = subject
                msg['From'] = sender_email
                msg['To'] = email
                
                with smtplib.SMTP(smtp_server, int(smtp_port)) as server:
                    server.starttls()
                    if smtp_user and smtp_pass:
                        server.login(smtp_user, str(smtp_pass))
                    server.send_message(msg)
                status = "sent"
            except Exception as e:
                print(f"[Outreach Sender Tool] Failed to send email via SMTP: {e}")
                status = "failed"
        else:
            status = "sent (simulated)"
    else:
        status = f"cancelled ({decision})"

    # Generate DBRecord
    record = DBRecord(
        icp=icp,
        company=company,
        contact_name=contact_name,
        contact_role=contact_role,
        email=email,
        subject=subject,
        message=message,
        intent_score=intent_score,
        intent_label=intent_label,
        status=status,
        source="ai-generated",
        created_at=timestamp,
        opened=False,
        replied=False
    )
    
    return record
