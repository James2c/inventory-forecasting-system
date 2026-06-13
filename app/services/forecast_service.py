from sqlalchemy.orm import Session
from app.models.product import Product
from app.models.demand_history import DemandHistory


SAFETY_DAYS = 7


def calculate_forecast(db: Session, product_id: int):

    product = db.query(Product).filter(Product.id == product_id).first()

    if not product:
        return None

    demand_records = (
        db.query(DemandHistory)
        .filter(DemandHistory.product_id == product_id)
        .all()
    )

    if not demand_records:
        return None

    total_quantity = sum(r.quantity for r in demand_records)
    num_days = len(demand_records)

    avg_daily_demand = float(total_quantity / num_days)

    safety_stock = float(avg_daily_demand * SAFETY_DAYS)

    reorder_point = float((avg_daily_demand * product.lead_time_days) + safety_stock)

    current_inventory = product.current_inventory

    reorder_required = current_inventory <= reorder_point

    return {
        "product_id": product_id,
        "product_name": product.name,
        "average_daily_demand": round(avg_daily_demand, 2),
        "safety_stock": round(safety_stock, 2),
        "reorder_point": round(reorder_point, 2),
        "current_inventory": current_inventory,
        "reorder_required": reorder_required
    }