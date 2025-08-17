from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Annotated, Literal
import uvicorn
import joblib

# Initialize app
app = FastAPI(title="Insurance Charges Prediction API")

# Load your trained model
try:
    model = joblib.load("model.pkl")  # Make sure model.pkl exists
except:
    model = None


# Define input schema
class UserInput(BaseModel):
    age: Annotated[int, Field(gt=0, description="The age of the patient", example=30)]
    bmi: Annotated[float, Field(gt=0, description="The Body Mass Index of the patient", example=25.0)]
    children: Annotated[int, Field(ge=0, description="The number of children the patient has", example=2)]
    sex_male: Literal[0, 1]
    smoker_yes: Literal[0, 1]
    region_northwest: Literal[0, 1]
    region_southeast: Literal[0, 1]
    region_southwest: Literal[0, 1]


@app.get("/")
def root():
    return {"message": "Insurance Prediction API is running 🚀"}


@app.post("/predict")
def predict(data: UserInput):
    if model is None:
        raise HTTPException(status_code=500, detail="Model not loaded. Please check model.pkl")

    try:
        features = [
            data.age,
            data.bmi,
            data.children,
            data.sex_male,
            data.smoker_yes,
            data.region_northwest,
            data.region_southeast,
            data.region_southwest,
        ]
        prediction = model.predict([features])[0]
        return {"prediction": float(prediction)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
