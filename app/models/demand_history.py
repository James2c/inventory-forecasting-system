from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import Date
from sqlalchemy import ForeignKey

from sqlalchemy.orm import relationship

from app.database.database import Base


class DemandHistory(Base):
    __tablename__ = "demand_history"

    id = Column(Integer, primary_key=True)

    product_id = Column(
        Integer,
        ForeignKey("products.id"),
        nullable=False
    )

    date = Column(Date, nullable=False)

    quantity = Column(Integer, nullable=False)

    product = relationship(
        "Product",
        back_populates="demand_history"
    )