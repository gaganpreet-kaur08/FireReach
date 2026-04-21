from schemas import RunAgentRequest, RunAgentResponse
from tools.signal_harvester import tool_signal_harvester
from tools.research_analyst import tool_research_analyst
from tools.outreach_sender import tool_outreach_automated_sender

async def run_fire_reach_agent(request: RunAgentRequest) -> RunAgentResponse:
    """
    Executes the FireReach Agent workflow strictly sequentially.
    1. Harvest Signals
    2. Analyze Account
    3. Send Outreach
    """
    print(f"[Agent] Starting pipeline for {request.company_name}...")

    # Step 1: Signal Capture
    print(f"[Agent] Step 1: Harvesting signals for {request.company_name}...")
    signals_output = await tool_signal_harvester(company_name=request.company_name)
    signals_dict = signals_output.model_dump()

    # Step 2: Contextual Research
    print(f"[Agent] Step 2: Researching and analyzing against ICP...")
    research_output = await tool_research_analyst(
        company_name=request.company_name,
        signals=signals_dict,
        icp=request.icp
    )
    account_brief = research_output.account_brief

    # Step 3: Outreach Execution
    print(f"[Agent] Step 3: Generating and sending personalized email...")
    outreach_output = await tool_outreach_automated_sender(
        company_name=request.company_name,
        candidate_email=request.candidate_email,
        account_brief=account_brief,
        signals=signals_dict
    )

    print(f"[Agent] Pipeline complete for {request.company_name} ({outreach_output.delivery_status}).")

    return RunAgentResponse(
        signals=signals_dict,
        account_brief=account_brief,
        email_subject=outreach_output.email_subject,
        email_body=outreach_output.email_body,
        delivery_status=outreach_output.delivery_status
    )
