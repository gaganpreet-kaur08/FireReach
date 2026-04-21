import json
from typing import Dict
from llm_client import generate_structured_response
from schemas import ResearchAnalystOutput

async def tool_research_analyst(company_name: str, signals: Dict[str, str], icp: str) -> ResearchAnalystOutput:
    """
    Tool 2: Research Analyst
    Converts raw signals + ICP into a strategic account brief using an LLM.
    """
    prompt = f"""
You are an expert Sales Engineer and Account Analyst.
Analyze the target company based on the harvested signals and our Ideal Customer Profile (ICP).

Target Company: {company_name}
ICP: {icp}

Harvested Signals:
{json.dumps(signals, indent=2)}

Task:
Write a precise, strategic two-paragraph Account Brief.
1. In the first paragraph, highlight the business growth signals.
2. In the second paragraph, connect those signals to our ICP and explain exactly why the company is a good target right now.

Respond as a JSON object matching the ResearchAnalystOutput schema.
"""
    # Use structured output for deterministic JSON matching our Pydantic model
    output = await generate_structured_response(
        prompt=prompt,
        response_schema=ResearchAnalystOutput,
        model='llama-3.3-70b-versatile'
    )
    
    return output
