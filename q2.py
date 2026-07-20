from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Literal

app = FastAPI(title="Proration Calculator API")

class ProrationRequest(BaseModel):
    old_price: float
    new_price: float
    days_remaining: float
    days_in_actual_month: float
    spec: Literal["v1", "v2"]

class ProrationResponse(BaseModel):
    charge: float

@app.post("/charge", response_model=ProrationResponse)
@app.post("/", response_model=ProrationResponse)
def calculate_charge(data: ProrationRequest):
    price_diff = data.new_price - data.old_price

    if data.spec == "v1":
        charge = price_diff * (data.days_remaining / 30.0)
    elif data.spec == "v2":
        if data.days_in_actual_month == 0:
            raise HTTPException(status_code=400, detail="days_in_actual_month cannot be 0")
        charge = price_diff * (data.days_remaining / data.days_in_actual_month)
    else:
        raise HTTPException(status_code=400, detail="Invalid spec version")

    return {"charge": charge}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)