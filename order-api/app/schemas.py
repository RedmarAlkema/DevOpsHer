from datetime import datetime
from pydantic import BaseModel


class OrderCreate(BaseModel):
	customer: str
	item: str
	quantity: int


class Order(OrderCreate):
	id: int
	created_at: datetime

