from schemas import FindContactsResponse
from llm_client import generate_structured_response

async def tool_find_contacts(icp: str, company_name: str, company_news: str) -> FindContactsResponse:
    """
    Step 4 & 5: Suggest decision-makers based on ICP + News with Priority.
    """
    prompt = f"""
    You are an expert Research Analyst.
    Target Company: {company_name}
    Recent News: {company_news}
    Our ICP targeting strategy: {icp}
    
    Suggest up to 3 potential decision-makers we should reach out to at this company.
    If exact names are unknown, provide plausible full names.
    Determine the most relevant role based on the news and ICP.
    Estimate their email address (`email_guess`).
    Assign a `priority` as either "High" or "Medium" based on how likely they are the final decision-maker.
    
    Respond in JSON matching the FindContactsResponse schema which contains a list called 'contacts'.
    """
    
    output = await generate_structured_response(
        prompt=prompt,
        response_schema=FindContactsResponse,
        model='llama-3.3-70b-versatile'
    )
    return output
