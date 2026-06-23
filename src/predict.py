from pathlib import Path

import joblib
import pandas as pd

from src.train import FEATURES, MODEL_PATH, train_model


def ensure_model_exists():
    if not Path(MODEL_PATH).exists():
        train_model()


def predict_one(age, monthly_charges, support_tickets):
    ensure_model_exists()
    model = joblib.load(MODEL_PATH)
    row = pd.DataFrame(
        [
            {
                "age": age,
                "monthly_charges": monthly_charges,
                "support_tickets": support_tickets,
            }
        ],
        columns=FEATURES,
    )
    return int(model.predict(row)[0])
