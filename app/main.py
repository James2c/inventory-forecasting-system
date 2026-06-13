from fastapi import FastAPI
from app.api.products import router as product_router
from app.api.demand import router as demand_router
from app.api.forecast import router as forecast_router

app = FastAPI(
    title="Inventory Forecasting Assistant"
)

app.include_router(product_router)
app.include_router(demand_router)
app.include_router(forecast_router)

@app.get("/")
def root():
    return {
        "message": "Inventory Forecasting Assistant API"
    }