from pathlib import Path
import pandas as pd
from flask import Flask, render_template, request, jsonify
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score

ROOT = Path(__file__).resolve().parent
DATA_PATH = ROOT / "dataset" / "electricity_data.csv"

app = Flask(__name__)
app.config["SECRET_KEY"] = "electricity-bill-demo-key"

def build_model():
    """Train a fresh model from the included demo CSV; avoids stale pickle/version issues."""
    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Dataset not found: {DATA_PATH}")
    data = pd.read_csv(DATA_PATH)
    required = {"units", "connection_type", "month", "bill_amount"}
    missing = required - set(data.columns)
    if missing:
        raise ValueError(f"Dataset is missing columns: {', '.join(sorted(missing))}")

    X = data[["units", "connection_type", "month"]].copy()
    y = data["bill_amount"].astype(float)
    numeric = ["units"]
    categorical = ["connection_type", "month"]
    prep = ColumnTransformer([
        ("number", "passthrough", numeric),
        ("category", OneHotEncoder(handle_unknown="ignore"), categorical),
    ])
    model = Pipeline([
        ("preprocess", prep),
        ("regressor", RandomForestRegressor(n_estimators=160, random_state=42, min_samples_leaf=2)),
    ])
    model.fit(X, y)
    return model, data

MODEL, TRAINING_DATA = build_model()

def predict_bill(units, connection_type, month):
    row = pd.DataFrame([{
        "units": float(units),
        "connection_type": connection_type,
        "month": month
    }], columns=["units", "connection_type", "month"])
    return max(0, round(float(MODEL.predict(row)[0])))

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    error = None
    values = {"units": "", "connection_type": "Domestic", "month": "November"}
    if request.method == "POST":
        values = {
            "units": request.form.get("units", "").strip(),
            "connection_type": request.form.get("connection_type", "").strip(),
            "month": request.form.get("month", "").strip()
        }
        try:
            if not values["units"]:
                raise ValueError("Enter your electricity usage in units.")
            units = float(values["units"])
            if not 1 <= units <= 5000:
                raise ValueError("Units must be between 1 and 5,000.")
            if values["connection_type"] not in ["Domestic", "Commercial"]:
                raise ValueError("Choose a valid connection type.")
            if values["month"] not in [
                "January", "February", "March", "April", "May", "June",
                "July", "August", "September", "October", "November", "December"
            ]:
                raise ValueError("Choose a valid billing month.")
            result = predict_bill(units, values["connection_type"], values["month"])
        except (ValueError, TypeError) as exc:
            error = str(exc)
        except Exception:
            app.logger.exception("Prediction failed")
            error = "We couldn't calculate this estimate. Please check your entries and try again."
    return render_template("index.html", result=result, error=error, values=values)

@app.get("/health")
def health():
    return jsonify({"status": "ok", "model": "trained", "dataset_rows": int(len(TRAINING_DATA))})

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
