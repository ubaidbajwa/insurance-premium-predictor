from pydantic import BaseModel, Field, field_validator
from typing import Literal
from typing import Dict

class UserInput(BaseModel):
    age: int = Field(..., ge=18, le=100, description="Age of the user")
    sex: Literal['male', 'female'] = Field(..., description="Gender of the user")
    bmi: float = Field(..., gt=10, lt=60, description="Body Mass Index")
    children: int = Field(..., ge=0, le=10, description="Number of children")
    smoker: Literal['yes', 'no'] = Field(..., description="Is the user a smoker?")
    region: Literal['southwest', 'southeast', 'northwest', 'northeast'] = Field(..., description="Region of the user")

    # SECOND IMPROVEMENT: Field Validator for 'sex'
    @field_validator('sex', mode='before')
    @classmethod
    def format_sex(cls, value):
        if isinstance(value, str):
            # Strip spaces and convert to lowercase
            return value.strip().lower()
        return value

    # SECOND IMPROVEMENT: Field Validator for 'smoker'
    @field_validator('smoker', mode='before')
    @classmethod
    def format_smoker(cls, value):
        if isinstance(value, str):
            return value.strip().lower()
        return value

    # SECOND IMPROVEMENT: Field Validator for 'region'
    @field_validator('region', mode='before')
    @classmethod
    def format_region(cls, value):
        if isinstance(value, str):
            return value.strip().lower()
        return value



# FINAL IMPROVEMENT: Output Validation Schema
class PredictionResponse(BaseModel):
    status: str = Field(..., description="Status of the API call", json_schema_extra={"example": "success"})
    predicted_category: str = Field(..., description="The predicted premium category", json_schema_extra={"example": "Low"})
    confidence: float = Field(..., description="Confidence score of the prediction", json_schema_extra={"example": 0.85})
    class_probabilities: Dict[str, float] = Field(..., description="Probabilities of all classes", json_schema_extra={"example": {"High": 0.1, "Low": 0.85, "Medium": 0.05}})