import asyncio
import random
from schemas import SignalHarvesterOutput

async def tool_signal_harvester(company_name: str) -> SignalHarvesterOutput:
    """
    Tool 1: Signal Harvester
    Fetches deterministic company signals from "APIs/Search".
    (Mocked for this implementation, but returns structured data)
    """
    # Simulate API latency
    await asyncio.sleep(1.5)

    # In a real app, you'd call Clearbit, LinkedIn API, Crunchbase, etc.
    # We provide somewhat contextual mocked data based on the requested example for demo purposes
    if company_name.lower() == "snyk":
        return SignalHarvesterOutput(
            funding_news="Recently raised $196M in Series G funding, valuing the company at $7.4B.",
            leadership_changes="Hired a new Chief Information Security Officer (CISO) last month.",
            hiring_trends="Actively hiring 50+ engineers globally, mostly in Cloud Security and DevSecOps.",
            tech_stack_changes="Recently integrated AWS Security Hub and Kubernetes auto-scaling.",
            social_mentions="C-suite recently posted on LinkedIn about shifting left and developer-first security.",
            growth_signals="Revenue grew 150% YoY; strong enterprise expansion."
        )
    
    # Generic fallback
    return SignalHarvesterOutput(
        funding_news=f"{company_name} secured a generic Series B round 3 months ago.",
        leadership_changes="Expanded the VP Engineering leadership tier.",
        hiring_trends="Strong engineering hiring, 15 open roles.",
        tech_stack_changes="Adopting modern cloud-native deployment patterns.",
        social_mentions="High activity on technical blogs and open source.",
        growth_signals="Expanded office locations and active user base."
    )
