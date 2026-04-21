# Deployment Guide: FireReach

## Option 1: Render.com (Recommended for Backend)

1. Create a new **Web Service** on Render.
2. Connect your GitHub repository.
3. Configure settings:
   - **Root Directory:** `backend`
   - **Environment:** `Python 3`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `uvicorn main:app --host 0.0.0.0 --port 10000`
4. Add Environment Variables:
   - Set `GEMINI_API_KEY` to your Gemini API Token.
5. Update Frontend CORS:
   - In `backend/main.py`, update `allow_origins=["*"]` to your eventual frontend domain if desired.

## Option 2: Vercel (For the Vanilla Frontend)

1. Create a new **Project** on Vercel.
2. Connect your GitHub repository.
3. Configure settings:
   - **Framework Preset:** `Other`
   - **Root Directory:** `frontend`
   - **Build Command:** Leave blank (no build step for vanilla JS/CSS).
   - **Output Directory:** `.`
4. Deploy.
5. **Important:** Update `frontend/app.js` to point the `fetch(http://localhost:8000/api/run)` call to your deployed Render backend URL.
