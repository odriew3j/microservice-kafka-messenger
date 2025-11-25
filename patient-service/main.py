from fastapi import FastAPI, HTTPException
from models import PatientRequest, PatientResponse
from kafka_producer import send_patient_created_event
import requests
import os
import logging

logging.basicConfig(level=logging.INFO)
app = FastAPI()

patients_db = []
counter = 1

BILLING_URL = os.getenv("BILLING_URL", "http://localhost:5001/billing/create")

@app.get("/patients")
def get_patients():
    return patients_db

@app.post("/patients", response_model=PatientResponse)
def create_patient(req: PatientRequest):
    global counter
    patient = {
        "id": counter,
        "name": req.name,
        "email": req.email
    }
    patients_db.append(patient)
    counter += 1

    # Call Billing Service
    try:
        billing_resp = requests.post(BILLING_URL, json=patient, timeout=5)
        billing_resp.raise_for_status()
        logging.info("Billing service response: %s", billing_resp.json())
    except Exception as e:
        # for demo keep going but log error
        logging.error("Billing service call failed: %s", e)

    # Send Kafka event
    try:
        send_patient_created_event(patient)
    except Exception as e:
        logging.error("Failed to send Kafka event: %s", e)

    return patient
