from pydantic import BaseModel,EmailStr, Field,AnyUrl
from typing import Dict,Any,List, Optional,Annotated #we use Annotated to add metadata to the fields

class Patient(BaseModel):
    name:Annotated[str,Field(max_length=50, min_length=1, description="The name of the patient", example="John Doe")]
    age: int= Field(gt=0,lt=100, description="The age of the patient, must be greater than 0")
    email: EmailStr 
    linkdin:AnyUrl
    married: bool = False
    allergies: list[str] = []
    address: dict[str, str] = {}

def insert_patient(patient: Patient):
    print(patient.name, patient.age,patient.married,patient.email)
    print("Patient added successfully")

Patient_info = {"name": "John Doe", "age": 30,"email":"abc@gmail.com", "linkdin": "https://linkedin.com/in/johndoe","married": True, "allergies": ["pollen", "nuts"], "address": {"street": "123 Main St", "city": "Anytown"}}
patient1 = Patient(**Patient_info)

insert_patient(patient1)  # ✅ Works fine
