from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Float
from sqlalchemy.orm import relationship

from app.database.database import Base


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    sku = Column(String, unique=True, nullable=False)
    name = Column(String, nullable=False)
    current_inventory = Column(Integer, default=0)
    lead_time_days = Column(Integer, default=7)
    unit_cost = Column(Float, nullable=False)

    demand_history = relationship(
    "DemandHistory",
    back_populates="product",
    cascade="all, delete-orphan"
)