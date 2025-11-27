from app.db.database import get_session
from models import Item

async def create_item(name, price, category):
    async with get_session() as session:
        new_item = Item(name=name, price=price, category=category)
        session.add(new_item)
        await session.commit()
        return new_item
