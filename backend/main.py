
from fastapi import FastAPI, Request, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import os
from dotenv import load_dotenv
import motor.motor_asyncio
import time

# Routers
from routes import outreach, campaigns, dashboard

load_dotenv()

app = FastAPI(title="FireReach Autonomous Outreach Engine - SaaS Upgrade")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    response.headers["X-Process-Time"] = str(process_time)
    return response

# MongoDB Connection
@app.on_event("startup")
async def startup_db_client():
    mongo_uri = os.getenv("MONGO_URI", "mongodb://localhost:27017")
    app.mongodb_client = motor.motor_asyncio.AsyncIOMotorClient(mongo_uri)
    app.mongodb = app.mongodb_client.firereach # Database name
    print("Database connected.")

@app.on_event("shutdown")
async def shutdown_db_client():
    app.mongodb_client.close()
    print("Database disconnected.")

app.include_router(outreach.router, prefix="/api", tags=["Outreach (Legacy)"])
app.include_router(campaigns.router, prefix="/api/campaigns", tags=["Campaigns"])
app.include_router(dashboard.router, prefix="/api/dashboard", tags=["Dashboard"])

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
