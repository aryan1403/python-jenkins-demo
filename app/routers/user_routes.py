from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas import UserCreate
from app.crud.user_crud import create_user, get_users
from app.db.database import get_db

router = APIRouter()

@router.post("/")
async def add_user(user: UserCreate, db: AsyncSession = Depends(get_db)):
    return await create_user(db, user)

@router.get("/")
async def list_users(db: AsyncSession = Depends(get_db)):
    return await get_users(db)
