from pydantic import BaseModel
from typing import Optional, Dict, Any, List
from pydantic import EmailStr, AnyUrl, field_validator, model_validator, computed_field
class Patient(BaseModel):
    name: str
    email: EmailStr
    age: int
    weight: float
    height: float
    married: bool = False
    allergies: List[str] = []
    address: Dict[str, str] = {}
    linkdin: AnyUrl
    contact_detail: Dict[str, str]

patient_info = {
    "name": "John Doe",
    "email": "abc@gmail.com",
    "age": 30,  
    "weight": 70.5,
    "height": 1.75,
    "married": True,
    "allergies": ["pollen", "nuts"],
    "address": {"street": "123 Main St", "city": "Anytown"},
    "linkdin": "https://linkedin.com/in/johndoe",
    "contact_detail": {"phone": "123-456-7890"}
}
patient1 = Patient(**patient_info)
print(patient1)
print(f"Patient {patient1.name} added successfully with age {patient1.age}, weight {patient1.weight}, height {patient1.height}, married: {patient1.married}, allergies: {patient1.allergies}, address: {patient1.address}, linkdin: {patient1.linkdin} and contact detail: {patient1.contact_detail}.")
temp=patient1.model_dump_json()
print(temp)
print(type(temp))