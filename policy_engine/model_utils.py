import os
import joblib
from pathlib import Path

# Setup paths
POLICY_ENGINE_DIR = Path(__file__).parent
MODELS_DIR = POLICY_ENGINE_DIR / "models"
MODEL_PATH = MODELS_DIR / "policy_engine_model.pkl"

def save_model(model):
    """Saves the trained model to the models directory."""
    os.makedirs(MODELS_DIR, exist_ok=True)
    joblib.dump(model, MODEL_PATH)
    print(f"Model saved to {MODELS_DIR}/")

def load_model():
    """Loads the trained model from the models directory."""
    if not MODEL_PATH.exists():
        raise FileNotFoundError(f"Model not found at {MODEL_PATH}. Train the model first.")
    return joblib.load(MODEL_PATH)
