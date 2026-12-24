import pickle
import pandas as pd
import numpy as np
from backend.src.config import MODEL_PATH, MODEL_VERSION

# Model load karna
with open(MODEL_PATH, "rb") as f:
    ml_model = pickle.load(f)

# Saari classes ke naam nikalna (Low, Medium, High)
CLASS_LABELS = ml_model.classes_

def predict_output(input_df: pd.DataFrame):
    """
    Takes a dataframe, returns the predicted class, confidence, 
    and probabilities of all classes.
    """
    # 1. Class predict karna (Low, Medium, High)
    predicted_class = ml_model.predict(input_df)[0]
    
    # 2. Har class ki probability nikalna
    probabilities = ml_model.predict_proba(input_df)[0]
    
    # 3. Confidence score (us class ki probability jo predict hui)
    confidence = float(np.max(probabilities))
    
    # 4. Saari classes ki probability ek dictionary mein daalna
    class_probabilities = {
        str(label): float(prob) for label, prob in zip(CLASS_LABELS, probabilities)
    }
    
    return predicted_class, round(confidence, 2), class_probabilities

def get_model_version():
    return MODEL_VERSION

def is_model_loaded():
    return ml_model is not None