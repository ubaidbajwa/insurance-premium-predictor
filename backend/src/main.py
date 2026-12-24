from fastapi import FastAPI
from fastapi.responses import JSONResponse
from backend.src.schemas import UserInput, PredictionResponse # Naya Response Model import kiya
from backend.src.utils import create_features
from backend.src.model_loader import predict_output, get_model_version, is_model_loaded
import pandas as pd

app = FastAPI(title="Insurance Premium Prediction API", version="1.0.0")

@app.get("/", tags=["General"])
def home():
    return {
        "message": "Welcome to the Insurance Premium Prediction API",
        "docs_url": "/docs",
        "health_check": "/health"
    }

@app.get("/health", tags=["General"])
def health_check():
    return {
        "status": "ok",
        "model_version": get_model_version(),
        "model_loaded": is_model_loaded()
    }

# FINAL IMPROVEMENT: response_model add kiya gaya hai
@app.post("/predict", response_model=PredictionResponse, tags=["Prediction"])
def predict_premium(data: UserInput):
    try:
        features_dict = create_features(data)
        input_df = pd.DataFrame(features_dict)
        
        predicted_class, confidence, probabilities = predict_output(input_df)
        
        # Response format exactly humare PredictionResponse model ke mutabiq hai
        return {
            "status": "success",
            "predicted_category": predicted_class,
            "confidence": confidence,
            "class_probabilities": probabilities
        }
        
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={
                "status": "error",
                "message": "An error occurred during prediction.",
                "details": str(e)
            }
        )