# Philippine Weather ML — CPE ELEC 1

## Setup (Windows / VS Code)
1. Install Python 3.11 or 3.12, and VS Code Python extension.
2. Open this folder in VS Code. In Terminal → New Terminal:
   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```
   If PowerShell blocks activation, use `.\.venv\Scripts\python.exe` instead of `python` for subsequent commands.
3. Download real Philippine historical **reanalysis** observations (internet required):
   ```powershell
   python download_data.py
   ```
   Default: 10 Philippine cities, 2023–2025. Can take several minutes and downloads a large CSV.
4. Train and evaluate ML:
   ```powershell
   python train_model.py
   ```
5. Start Flask:
   ```powershell
   python app.py
   ```
6. Open http://127.0.0.1:5000 and sign in with `student` / `Weather123!` (DEMO ONLY).

## Scientific and ethical limitations
- Source: Open-Meteo historical weather archive (ERA5/reanalysis). It is **not a Kaggle dataset**; instructor approval required if Kaggle is mandatory.
- Labels are **derived from the API's WMO weather codes**, not independently annotated weather station observations. The model approximates these categories, and may learn the same signals used by the source weather model. This is a demonstration of classification, **not independent weather forecasting**.
- Precipitation and cloud cover are deliberately excluded from features to reduce direct target-label leakage. Inputs: temperature, humidity, pressure, wind speed, wind direction, cloud cover. (Cloud cover remains predictive of clear/cloudy labels; explicitly disclose this overlap.)
- All cities share calendar-based chronological train/validation/test boundaries; no random split. Winner chosen on validation macro F1; final test evaluated once. Baseline included. Missing values imputed using train-fitted median.
- Rare classes can be absent from some splits. Inspect class distribution, F1, and confusion matrix before reporting performance.
- Dashboard's hourly/5-day forecast comes directly from Open-Meteo. The ML model classifies **current** weather features only; it does not predict future weather.
- The confidence is the model's raw class probability, not a calibrated certainty. Never use for safety decisions.
- Demo login uses environment-variable credentials; not production authentication. Change FLASK_SECRET_KEY, APP_USERNAME, APP_PASSWORD for deployment, disable debug mode, use HTTPS and a proper user database.
- API requires internet. No fake metrics or fabricated dataset shipped.

## Data citations
Open-Meteo Historical Weather API: https://open-meteo.com/en/docs/historical-weather-api
Open-Meteo Forecast API: https://open-meteo.com/en/docs

## Kaggle requirement
If instructor strictly requires a dataset hosted on Kaggle, request approval for the above sourced dataset, or select a verified Philippine Kaggle dataset with dates, geographic coordinates, numeric features, weather-condition labels, and sufficient class coverage. Do not rename another country's dataset as Philippine data.
