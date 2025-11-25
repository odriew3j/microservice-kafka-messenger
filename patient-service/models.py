from pydantic import BaseModel, EmailStr

class PatientRequest(BaseModel):
    name: str
    email: EmailStr

class PatientResponse(PatientRequest):
    id: int
