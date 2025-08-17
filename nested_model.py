from pydantic import BaseModel
class address(BaseModel):
    street: str
    city: str
    state: str
    zip_code: str
class Patient(BaseModel):
    name:str
    age:int
    gender:str
    address:address

address_info = {
    "street": "123 Main St",
    "city": "Anytown",
    "state": "CA",
    "zip_code": "12345"
}
address_instance = address(**address_info)
Patient_info = {
    "name": "John Doe",
    "age": 30,
    "gender": "Male",
    "address": address_instance
}
Patient1= Patient(**Patient_info)
print(Patient1)
print(Patient1.address.street)
print(Patient1.address.city)
print(Patient1.address.state)
print(Patient1.address.zip_code)
