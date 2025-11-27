from pydantic import BaseModel

class UserCreate(BaseModel):
    name: str
    email: str

class OrderCreate(BaseModel):
    item: str
    price: float
    user_id: int
