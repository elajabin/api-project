from fastapi import FastAPI
from pydantic import BaseModel
from .utils import analyze_phone_number

app = FastAPI(title="Phone Number Analyzer API")

class PhoneInput(BaseModel):
    number: str

@app.get("/")
def home():
    return {"message": "Welcome to the Phone Analyzer API!"}

@app.post("/analyze")
def analyze_number(data: PhoneInput):
    result = analyze_phone_number(data.number)
    return result
