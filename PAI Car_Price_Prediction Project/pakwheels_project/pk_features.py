"""Shared helpers for the PakWheels price-prediction project.

Kept in a small module (instead of inside a notebook) so that the saved model
can be loaded again in 04_price_prediction.ipynb: a pickled pipeline needs to
find the same function it was trained with.
"""
import numpy as np
import pandas as pd

# Listings in the dataset were posted in April-May 2024, so "age" is measured
# against 2024. The same reference year is used when predicting.
REFERENCE_YEAR = 2024

NUMERIC_COLS = ["vehicle_age", "mileage", "engine_capacity"]
ENGINEERED_COLS = ["vehicle_age_sq", "log_mileage", "km_per_year"]
CATEGORICAL_COLS = ["make", "make_model", "city", "fuel_type",
                    "transmission", "assembly", "registered"]
FEATURE_COLS = NUMERIC_COLS + CATEGORICAL_COLS   # raw inputs to the pipeline


def add_engineered_features(X: pd.DataFrame) -> pd.DataFrame:
    """Add age^2, log(mileage) and kilometres-per-year to a feature frame."""
    X = X.copy()
    age = X["vehicle_age"].astype(float)
    X["vehicle_age_sq"] = age ** 2
    X["log_mileage"] = np.log1p(X["mileage"].astype(float))
    X["km_per_year"] = X["mileage"].astype(float) / (age + 1.0)
    return X
