from pydantic import BaseModel, Field, ValidationError,field_validator,model_validator,computed_field
from typing import Dict, Any, List, Optional, Annotated  # we use Annotated to add metadata to the fields
from pydantic import EmailStr, AnyUrl
class Patient(BaseModel):
    name:str
    email: EmailStr
    age:int
    weight: float
    height: float
    married: bool = False
    allergies: List[str] = []
    address: Dict[str, str] = {}
    linkdin: AnyUrl
    contact_detail:Dict[str,str]
    #model validator work on more than one field
    @model_validator(mode="after")
    @classmethod
    def validate_emergency_contact(cls,model):
        if model.age>60 and "emergency" not in model.contact_detail:
            raise ValueError("Emergency contact is required for patients over 60 years old")
        return model
    
    @field_validator("age")
    @classmethod
    def age_validator(cls,value):
        if value<0:
            raise ValueError("Age must be a positive integer")
        if value>120:
            raise ValueError("Age must be less than 120")
        return value
    @model_validator(mode='after')
    @classmethod
    def validate_address(cls, model):
        if not model.address:
            raise ValueError("Address cannot be empty")
        return model
    @computed_field
    @property
    def calculate_bmi(self) -> float:
        bmi=round((self.weight/self.height**2), 2)
        return bmi

    

    @field_validator("name")
    @classmethod
    def name_validator(cls,v):
        return v.upper()
    @field_validator("email")
    @classmethod
    def email_validator(cls, v):
        valid_domain=["hdfc.com","icici.com"]
        domain_name = v.split('@')[-1]
        if domain_name not in valid_domain:
            raise ValueError(f"Email domain must be one of {valid_domain}")
        return v

def update_patient(patient: Patient):
    print(f"email: {patient.email}")
    print(f"Patient {patient.name} updated successfully with age {patient.age}, weight {patient.weight}, height {patient.height}, married: {patient.married}, allergies: {patient.allergies}, address: {patient.address}, linkdin: {patient.linkdin} and contact detail: {patient.contact_detail}. BMI: {patient.calculate_bmi}")

Patient_info = {
    "name": "John Doe",
    "email": "abc@icici.com",
    "age": 30,
    "weight": 70.5,
    "height": 1.9,
    "married": True,
    "allergies": ["pollen", "nuts"],
    "address": {"street": "123 Main St", "city": "Anytown"},
    "linkdin": "https://linkedin.com/in/johndoe",
    "contact_detail": {"phone": "123-456-7890"}

}
patient1 = Patient(**Patient_info)

update_patient(patient1)  # ✅ Works fine