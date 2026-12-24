from pathlib import Path

# Yahan hum saare constants rakhenge
MODEL_VERSION = "1.0.0"
MODEL_PATH = Path(__file__).resolve().parent.parent / "models" / "real_insurance_model.pkl"

# Allowed regions (Optional, for reference)
ALLOWED_REGIONS = ["southwest", "southeast", "northwest", "northeast"]