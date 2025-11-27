from fastapi import FastAPI
from app.routers import user_routes, order_routes
from app.database import init_db

app = FastAPI(title="Complex Python CI/CD App")

@app.on_event("startup")
async def startup_event():
    await init_db()

app.include_router(user_routes.router, prefix="/users", tags=["Users"])
app.include_router(order_routes.router, prefix="/orders", tags=["Orders"])

@app.get("/")
def root():
    return {"message": "CI/CD Python App Running"}
