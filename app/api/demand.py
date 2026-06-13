from fastapi import APIRouter
from fastapi import Depends
from fastapi import UploadFile
from fastapi import File

from sqlalchemy.orm import Session

import pandas as pd

from app.models.demand_history import DemandHistory

from app.database.deps import get_db
from app.services.demand_service import (
    get_demand_history
)

router = APIRouter(
    prefix="/demand",
    tags=["Demand"]
)


@router.get("/{product_id}")
def demand_history(
    product_id: int,
    db: Session = Depends(get_db)
):
    return get_demand_history(
        db,
        product_id
    )



@router.post("/upload")
async def upload_csv(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    df = pd.read_csv(file.file)

    for _, row in df.iterrows():

        record = DemandHistory(
            product_id=int(row["product_id"]),
            date=row["date"],
            quantity=int(row["quantity"])
        )

        db.add(record)

    db.commit()

    return {
        "message": f"{len(df)} records imported"
    }
