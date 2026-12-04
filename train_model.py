"""Validate the included data and report model quality on a held-out test split."""
from pathlib import Path
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score

ROOT = Path(__file__).resolve().parent
data = pd.read_csv(ROOT / "dataset" / "electricity_data.csv")
X = data[["units", "connection_type", "month"]]
y = data["bill_amount"]
prep = ColumnTransformer([
    ("number", "passthrough", ["units"]),
    ("category", OneHotEncoder(handle_unknown="ignore"), ["connection_type", "month"]),
])
model = Pipeline([
    ("preprocess", prep),
    ("regressor", RandomForestRegressor(n_estimators=160, random_state=42, min_samples_leaf=2)),
])
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model.fit(X_train, y_train)
predictions = model.predict(X_test)
print(f"Dataset rows: {len(data)}")
print(f"Mean Absolute Error (demo test split): Rs. {mean_absolute_error(y_test, predictions):.2f}")
print(f"R-squared (demo test split): {r2_score(y_test, predictions):.3f}")
print("Training check completed. The website trains its own model when it starts.")
