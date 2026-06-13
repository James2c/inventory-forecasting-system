from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.deps import get_db
from app.services.forecast_service import calculate_forecast

router = APIRouter(
    prefix="/forecast",
    tags=["Forecast"]
)


@router.get("/{product_id}")
def get_forecast(product_id: int, db: Session = Depends(get_db)):

    result = calculate_forecast(db, product_id)

    if not result:
        raise HTTPException(
            status_code=404,
            detail="Product or demand history not found"
        )

    return result