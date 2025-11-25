from fastapi import FastAPI
import uuid
from pydantic import BaseModel
import logging

logging.basicConfig(level=logging.INFO)
app = FastAPI()

class BillingRequest(BaseModel):
    id: int
    name: str
    email: str

@app.post("/billing/create")
def create_billing_account(req: BillingRequest):
    account_id = str(uuid.uuid4())
    logging.info(f"Creating billing account for patient {req.id} / {req.name}")
    # Simulate business logic / DB write
    return {
        "accountId": account_id,
        "status": "ACCOUNT_CREATED",
        "patientId": req.id
    }
