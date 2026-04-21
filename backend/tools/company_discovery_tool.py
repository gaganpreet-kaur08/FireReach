from schemas import FindCompaniesResponse
from llm_client import generate_structured_response

async def tool_discover_companies(icp: str) -> FindCompaniesResponse:
    """
    Step 2 & 3: Find companies using simulated news signals based on the given ICP,
    and apply smart lead scoring.
    """
    prompt = f"""
    You are an expert Research Analyst and SDR.
    The user has provided the following Ideal Customer Profile (ICP):
    {icp}
    
    Identify 5-10 highly relevant companies that fit this ICP using recent signals
    like funding, hiring, expansion, etc.
    
    For each company, provide:
    - company: The company name.
    - news: A crafted recent news signal.
    - reason: Why it matches the ICP.
    - intent_score: An integer from 0-100 indicating buying intent based on the news (e.g. strong signals like funding+hiring = 90+).
    - intent_label: Either "High 🔥" (80-100), "Medium ⚡" (50-79), or "Low" (<50).
    
    Return exactly matching the FindCompaniesResponse JSON schema which contains a list called 'companies'.
    """
    
    output = await generate_structured_response(
        prompt=prompt,
        response_schema=FindCompaniesResponse,
        model='llama-3.3-70b-versatile'
    )
    return output
