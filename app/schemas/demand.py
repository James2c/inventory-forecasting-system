from datetime import date

from pydantic import BaseModel


class DemandCreate(BaseModel):
    product_id: int
    date: date
    quantity: int


class DemandResponse(DemandCreate):
    id: int

    class Config:
        from_attributes = True