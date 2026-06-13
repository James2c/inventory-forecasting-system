import pandas as pd

from sqlalchemy.orm import Session

from app.models.demand_history import DemandHistory


def create_demand_record(
    db: Session,
    product_id: int,
    date,
    quantity: int
):
    record = DemandHistory(
        product_id=product_id,
        date=date,
        quantity=quantity
    )

    db.add(record)
    db.commit()
    db.refresh(record)

    return record


def get_demand_history(
    db: Session,
    product_id: int
):
    return (
        db.query(DemandHistory)
        .filter(
            DemandHistory.product_id == product_id
        )
        .order_by(DemandHistory.date)
        .all()
    )