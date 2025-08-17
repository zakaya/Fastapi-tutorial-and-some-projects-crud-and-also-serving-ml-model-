from fastapi import FastAPI, Path, HTTPException, Query
from pydantic import BaseModel, Field, computed_field
from fastapi.responses import JSONResponse
from typing import Dict, List, Annotated, Literal, Optional
import json

app = FastAPI()

# ------------------ MODELS ------------------

class Patient(BaseModel):
    id: Annotated[int, Field(gt=0, description="The unique identifier for the patient", example=1)]
    name: Annotated[str, Field(..., description="The name of the patient", example="John Doe")]
    address: Dict[str, str]
    email: str
    city: Annotated[str, Field(..., description="The city where the patient resides", example="Anytown")]

    age: Annotated[int, Field(gt=0, description="The age of the patient", example=30)]
    gender: Annotated[Literal['male', 'female', 'other'], Field(..., description="The gender of the patient", example="male")]
    allergies: List[str]
    height: Annotated[float, Field(gt=0, description="The height of the patient in meters", example=1.75)]
    weight: Annotated[float, Field(gt=0, description="The weight of the patient in kilograms", example=70)]

    @computed_field
    @property
    def bmi(self) -> float:
        return round(self.weight / (self.height ** 2), 2)


class PatientUpdate(BaseModel):
    name: Optional[Annotated[str, Field(description="The name of the patient", example="John Doe")]] = None
    address: Optional[Dict[str, str]] = None
    email: Optional[str] = None
    city: Optional[Annotated[str, Field(description="The city where the patient resides", example="Anytown")]] = None
    age: Optional[Annotated[int, Field(gt=0, description="The age of the patient", example=30)]] = None
    gender: Optional[Literal['male', 'female', 'other']] = None
    allergies: Optional[List[str]] = None
    height: Optional[float] = None
    weight: Optional[float] = None


# ------------------ HELPERS ------------------

def load_data():
    with open("patients.json", "r") as f:
        return json.load(f)

def save_data(patients: Dict[str, Dict]):
    with open("patients.json", "w") as f:
        json.dump(patients, f, indent=4)

# ------------------ ROUTES ------------------

@app.get("/")
def root():
    return {"message": "Hello World"}

@app.get("/about")
def about():
    return {"message": "A fully functional API to manage your patients record"}

@app.get("/patients")
def get_patients():
    return load_data()

@app.get("/patients/{patient_id}")
def get_patient(patient_id: int = Path(..., description="The ID of the patient to retrieve", example=1)):
    patients = load_data()
    pid_str = str(patient_id)
    if pid_str in patients:
        return patients[pid_str]
    raise HTTPException(status_code=404, detail="Patient not found")

@app.get("/sort")
def sort_patients(
    sort_by: str = Query(..., description="The field to sort by: height, weight, or bmi"),
    order: str = Query("asc", description="Sort in asc or desc order")
):
    valid_fields = ["height", "weight", "bmi"]
    if sort_by not in valid_fields:
        raise HTTPException(status_code=400, detail="Invalid sort field. Choose from height, weight, or bmi.")

    patients = load_data()

    try:
        sorted_patients = sorted(
            patients.items(),
            key=lambda x: float(x[1][sort_by]),
            reverse=(order == "desc")
        )
    except KeyError:
        raise HTTPException(status_code=400, detail=f"Field '{sort_by}' not found in patient records.")
    except ValueError:
        raise HTTPException(status_code=400, detail=f"Field '{sort_by}' contains non-numeric values.")

    return {k: v for k, v in sorted_patients}

@app.post("/patients")
def add_patient(patient: Patient):
    patients = load_data()
    patients[str(patient.id)] = patient.model_dump()
    save_data(patients)

    return JSONResponse(
        content={"message": "Patient added successfully", "patient": patient.model_dump()},
        status_code=201
    )

@app.put("/patients/{patient_id}")
def update_patient(patient_id: int, patient_update: PatientUpdate):
    patients = load_data()
    if str(patient_id) not in patients:
        raise HTTPException(status_code=404, detail="Patient not found")

    existing_patient = patients[str(patient_id)]
    updated_patient_info = patient_update.model_dump(exclude_unset=True)

    for key, value in updated_patient_info.items():
        existing_patient[key] = value

    existing_patient['id'] = patient_id  # Ensure ID remains unchanged
    patient_pydantic_obj = Patient(**existing_patient)

    patients[str(patient_id)] = patient_pydantic_obj.model_dump(exclude={"id"})  # ✅ FIXED
    save_data(patients)

    return JSONResponse(
        content={"message": "Patient updated successfully", "patient": patient_pydantic_obj.model_dump()},
        status_code=200
    )
