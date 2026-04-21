# Agent Reasoning Flow: FireReach

This document details the exact execution constraints and logical flows for the FireReach autonomous agent.

## Core Design Principle
The agent is built on a **Strict Sequential Reasoning** framework. It must execute exactly three tools in a defined order for every run. It is structurally impossible for the agent to skip a step or jump to Outreach without having completed Signal Capture and Contextual Research.

## Execution Pipeline (`backend/agent.py`)

### Step 1: `tool_signal_harvester`
**Goal:** Acquire deterministic ground truth data about a company.
- **Input:** `company_name`
- **Action:** Triggers external search/data providers (mocked in this demo).
- **Enforcement:** The system will not proceed until structured JSON containing `funding_news`, `hiring_trends`, etc., is returned. *The Agent is strictly prompt-engineered to not hallucinate this data.*

### Step 2: `tool_research_analyst`
**Goal:** Map the deterministic ground truth to the user's specific ICP.
- **Input:** `company_name`, `signals` (from Step 1), `icp` (from User).
- **Action:** A structured LLM call asking for a highly specific two-paragraph response.
- **Output:** The `account_brief`. Paragraph 1 highlights business signals. Paragraph 2 maps them to the ICP value proposition.

### Step 3: `tool_outreach_automated_sender`
**Goal:** Synthesize the research into a highly engaging, human-sounding outbound email.
- **Input:** `company_name`, `candidate_email`, `account_brief` (from Step 2), `signals` (from Step 1).
- **Action:** The LLM is strictly prompted to explicitly mention at least one signal from step 1, align with the account brief from step 2, and stay between 120-180 words.
- **Output:** The final `email_subject`, `email_body`, and `delivery_status`.

## Why this approach?
By breaking down the generation into smaller, deterministic functions rather than asking a single LLM prompt to "research and write an email", we dramatically reduce hallucination, increase personalization accuracy, and provide clear observability into the agent's reasoning process at each stage.
