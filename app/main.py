from fastapi import FastAPI

app = FastAPI(
    title="Inventory Forecasting Assistant"
)


@app.get("/")
def root():
    return {
        "message": "Inventory Forecasting Assistant API"
    }