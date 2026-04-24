from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import numpy as np
import pandas as pd
import sklearn
import joblib
import os
import sys

app = FastAPI(title="Agro ML API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# =========================
# Config Path
# =========================
MODEL_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "model", "model_pipeline.pkl"))

model = None

# =========================
# Environment / Version Info
# =========================
print(f"Python: {sys.version.splitlines()[0]}")
print(f"scikit-learn: {sklearn.__version__}")
print(f"numpy: {np.__version__}")
print(f"pandas: {pd.__version__}")
print(f"Model path resolved to: {MODEL_PATH}")

# =========================
# Load Model
# =========================
try:
    if os.path.exists(MODEL_PATH):
        model = joblib.load(MODEL_PATH)
        print("✅ Model loaded successfully!")
    else:
        print(f"⚠️  Model file not found at: {MODEL_PATH}")
except Exception as e:
    print("❌ Error loading model:", e)
    print("Please ensure the environment uses scikit-learn 1.5.2 and the model was saved with a compatible sklearn version.")


# =========================
# Request Schema (Updated for new dataset)
# =========================
class InputData(BaseModel):
    soil_type: str = "Loamy"  # Default value
    bulk_density: float
    organic_matter_pct: float
    cation_exchange_capacity: float
    salinity_ec: float
    buffering_capacity: float
    soil_moisture_pct: float
    moisture_limit_dry: int = 20  # Default value
    moisture_limit_wet: int = 80  # Default value
    moisture_regime: str = "optimal"  # Default value
    soil_temp_c: float
    air_temp_c: float
    thermal_regime: str = "optimal"  # Default value
    light_intensity_par: float
    soil_ph: float
    ph_stress_flag: int = 0  # Default value
    nitrogen_ppm: float = 50.0  # Default value
    phosphorus_ppm: float = 30.0  # Default value
    potassium_ppm: float = 200.0  # Default value
    nutrient_balance: str = "optimal"  # Default value
    plant_category: str = "vegetable"  # Default value
    suitability_score: float = 0.5  # Default value
    stress_level: int = 1  # Default value


# =========================
# Root Endpoint
# =========================
@app.get("/")
def read_root():
    return {
        "message": "🌱 Agro ML API is running",
        "status": "model_loaded" if model is not None else "model_not_loaded",
        "endpoints": ["/predict", "/health"]
    }


@app.get("/health")
def health():
    return {"status": "ok", "model_loaded": model is not None}


# =========================
# Prediction Endpoint
# =========================
@app.post("/predict")
def predict(data: InputData):
    if model is None:
        return {"error": "Model not loaded. Pastikan file model tersedia."}

    try:
        # Buat DataFrame sesuai urutan fitur saat training (dataset baru)
        input_df = pd.DataFrame([{
            "soil_type": data.soil_type,
            "bulk_density": data.bulk_density,
            "organic_matter_pct": data.organic_matter_pct,
            "cation_exchange_capacity": data.cation_exchange_capacity,
            "salinity_ec": data.salinity_ec,
            "buffering_capacity": data.buffering_capacity,
            "soil_moisture_pct": data.soil_moisture_pct,
            "moisture_limit_dry": data.moisture_limit_dry,
            "moisture_limit_wet": data.moisture_limit_wet,
            "moisture_regime": data.moisture_regime,
            "soil_temp_c": data.soil_temp_c,
            "air_temp_c": data.air_temp_c,
            "thermal_regime": data.thermal_regime,
            "light_intensity_par": data.light_intensity_par,
            "soil_ph": data.soil_ph,
            "ph_stress_flag": data.ph_stress_flag,
            "nitrogen_ppm": data.nitrogen_ppm,
            "phosphorus_ppm": data.phosphorus_ppm,
            "potassium_ppm": data.potassium_ppm,
            "nutrient_balance": data.nutrient_balance,
            "plant_category": data.plant_category,
            "suitability_score": data.suitability_score,
            "stress_level": data.stress_level
        }])

        # Prediksi menggunakan pipeline (termasuk preprocessing)
        prediction = model.predict(input_df)[0]
        proba = model.predict_proba(input_df)[0]

        return {
            "prediction": int(prediction),
            "interpretation": "Cocok untuk Tanaman ✅" if prediction == 1 else "Tidak Cocok untuk Tanaman ❌",
            "confidence": {
                "not_suitable": round(float(proba[0]) * 100, 2),
                "suitable": round(float(proba[1]) * 100, 2)
            }
        }

    except Exception as e:
        return {"error": str(e)}
