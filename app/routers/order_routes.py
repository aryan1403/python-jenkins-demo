from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.db.database import get_db
from app.models import Order, User

router = APIRouter(prefix="/orders", tags=["Orders"])

@router.get("/")
async def get_orders(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Order))
    return result.scalars().all()


@router.post("/")
async def create_order(user_id: int, amount: float, db: AsyncSession = Depends(get_db)):
    # check user exists
    user = await db.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    new_order = Order(user_id=user_id, amount=amount)
    db.add(new_order)
    await db.commit()
    await db.refresh(new_order)

    return new_order
