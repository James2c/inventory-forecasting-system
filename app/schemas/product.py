from pydantic import BaseModel


class ProductBase(BaseModel):
    sku: str
    name: str
    current_inventory: int
    lead_time_days: int
    unit_cost: float


class ProductCreate(ProductBase):
    pass


class ProductUpdate(BaseModel):
    sku: str | None = None
    name: str | None = None
    current_inventory: int | None = None
    lead_time_days: int | None = None
    unit_cost: float | None = None


class ProductResponse(ProductBase):
    id: int

    class Config:
        from_attributes = True