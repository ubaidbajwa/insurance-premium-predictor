# Insurance Premium Predictor

A Streamlit form sends a profile to a FastAPI service that classifies insurance premiums as Low, Medium, or High. The interface shows the predicted category, confidence, and probabilities for each class.

## How it works

- Pydantic validates age, BMI, number of children, and smoking status.
- The API prepares features with pandas and calls a scikit-learn classifier.
- GET /health reports model availability and version. POST /predict accepts a JSON profile.

This is a classification demo. It does not calculate a price or provide an insurance quote. Use synthetic profiles for testing.

## Before you start

Use Python 3.10 (the Docker image version) or Docker with Compose. Both workflows require a trusted model at `backend/models/real_insurance_model.pkl` before starting the API or running Compose. The serialized model stays local and is excluded from Git. There is no training workflow in this checkout. Pickle files can execute code during loading. Verify the source and checksum against a trusted record before use. Training data and model provenance are not supplied. Compose mounts the local file read-only at runtime. The Docker build excludes it.

## Project structure

- `backend/`: FastAPI application, model-loading code, and the local trained model.
- `frontend/`: Streamlit user interface and its Python dependencies.
- `notebooks/`: optional local exploratory notebooks.

## Run locally

Use a dedicated virtual environment in both terminals. Install backend dependencies from the project root:

```powershell
pip install -r backend/requirements.txt
```

In one terminal, start the API from the project root:

```powershell
uvicorn backend.src.main:app --reload
```

In another terminal, install and start the frontend:

```powershell
pip install -r frontend/requirements.txt
streamlit run frontend/app.py --server.address 127.0.0.1
```

Open the local UI at `http://localhost:8501`. The frontend connects to `http://127.0.0.1:8000` by default. Set `API_URL` to the backend base URL to use another address.

## Run with Docker Compose

Build both images and start the services from the project root:

```powershell
docker compose up --build
```

Open the frontend at `http://localhost:8502` and the API docs at `http://localhost:8000/docs`. Stop the services with `Ctrl+C`.

## Verify the service

After startup, run these commands in PowerShell with a fictional profile.

```powershell
Invoke-RestMethod http://127.0.0.1:8000/health
$sample = @{ age=35; bmi=24.5; children=1; smoker='no' }
Invoke-RestMethod http://127.0.0.1:8000/predict -Method Post -ContentType 'application/json' -Body ($sample | ConvertTo-Json)
```

Check that `model_loaded` is true and the prediction includes `predicted_category`, `confidence`, and `class_probabilities`. These checks cover service behavior. They do not establish model accuracy.
