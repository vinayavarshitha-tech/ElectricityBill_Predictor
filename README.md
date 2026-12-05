# Electricity Bill Predictor

A beginner-friendly, single-page ML + Flask website that estimates an electricity bill from:
- electricity units consumed
- connection type (Domestic / Commercial)
- billing month

## Run on Windows

1. Extract this folder.
2. Open Command Prompt inside the `Electricity-Bill-Predictor` folder.
3. Create and activate a virtual environment:

   ```cmd
   py -m venv venv
   venv\Scripts\activate
   ```

4. Install dependencies:

   ```cmd
   python -m pip install -r requirements.txt
   ```

5. Start the website:

   ```cmd
   python app.py
   ```

6. Live Demo on (https://electricitybill-predictor-1.onrender.com/)

To check the model's demo evaluation separately, run `python train_model.py`.

## Project structure

- `app.py` — Flask routes, input validation and prediction
- `train_model.py` — train/test evaluation script
- `dataset/electricity_data.csv` — simulated demonstration dataset
- `templates/index.html` — single-page interface
- `static/style.css` — visual design
- `static/script.js` — small frontend interactions
- `tests/test_app.py` — basic route and validation tests

## Important data note

The included CSV contains **simulated sample data** created for demonstrating the ML workflow. The model output is an educational estimate, not an official electricity bill or a guaranteed tariff calculation. It is not trained on verified customer bills or an official utility tariff. For real-world use, replace the sample data with verified historical bills and implement the applicable provider's current tariff rules.
