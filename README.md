# FireReach – Autonomous Outreach Engine

FireReach is a highly intelligent, specialized agent that automatically gathers intelligence on target companies, analyzes them against your Ideal Customer Profile (ICP), and generates hyper-personalized outreach.

## Features & Architecture
The system employs strict sequential agentic reasoning utilizing Gemini 2.5 Flash:

1. **Signal Capture (`tool_signal_harvester.py`)**: Gathers fresh company intelligence (funding, hiring, tech stack).
2. **Contextual Research (`tool_research_analyst.py`)**: Distills raw signals and ICP into a strategic Account Brief.
3. **Outreach Execution (`tool_outreach_sender.py`)**: Drafts a 120-180 word personalized email explicitly connecting the harvested signals to the ICP value proposition.

## Project Structure
- `backend/`: Python FastAPI application handling the AI agent pipeline.
- `frontend/`: A lightweight, modern vanilla HTML/CSS/JS dashboard.

## Setup Requirements
1. **Python 3.9+**
2. **Gemini API Key**

## Installation

### 1. Backend Setup
```bash
cd backend
python -m venv venv
# Windows:
env\Scripts\activate
# Mac/Linux:
# source venv/bin/activate

pip install -r requirements.txt
```

Create a `.env` file in the `backend/` directory (or copy from `.env.example`):
```env
GEMINI_API_KEY=your_actual_key_here
```

Start the FastAPI server:
```bash
uvicorn main:app --reload
```
The API will run at `http://localhost:8000/api/run`

### 2. Frontend Setup
Because this is a pure HTML/JS frontend, no Node/NPM installation is required.
Simply open `frontend/index.html` in your web browser. 
*(Alternatively, use an extension like Live Server in VSCode or run `python -m http.server 3000` in the frontend directory).*

## Usage
1. Open the UI.
2. Enter the **Target Company** (e.g., `Snyk`).
3. Enter the **Candidate Email** (e.g., `ciso@snyk.io`).
4. Describe your **Ideal Customer Profile (ICP)**.
5. Click **Run FireReach Pipeline** and watch the sequential reasoning stages complete.
