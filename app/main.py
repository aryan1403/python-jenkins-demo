from fastapi import FastAPI
from app.db.database import init_db
import asyncio

app = FastAPI(title="FastAPI + Postgres + Docker")

@app.on_event("startup")
async def startup_event():
    # Retry DB for up to 20 seconds
    for i in range(10):
        try:
            await init_db()
            print("✅ Database initialized!")
            break
        except Exception as e:
            print(f"⏳ DB not ready: retry {i+1}/10")
            await asyncio.sleep(2)

@app.get("/")
async def root():
    return {"message": "API running"}

