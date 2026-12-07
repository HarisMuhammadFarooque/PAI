# Used Car Price Prediction for the Pakistani Market (PakWheels)

Programming for AI - Section BAI-3C
Haris Farooque (25K-0038) · Ali Ahad (25K-0013)

Predicts the asking price of a used car from its listing details (make, model, model year, mileage, engine capacity,
city, fuel type, transmission, assembly, registration) using **Linear Regression** (baseline) and **Random Forest**,
trained on the Kaggle dataset *"Pakistan's Largest PakWheels Automobiles Listings"* (48,189 listings, April-May 2024).

## Project structure

```
pakwheels_project/
├── 01_data_loading_and_cleaning.ipynb   load, audit, clean, derive make/model, save clean data
├── 02_exploratory_data_analysis.ipynb   pandas groupby/pivot tables + matplotlib charts, correlation heatmap
├── 03_modeling_and_evaluation.ipynb     LR vs RF, tuning, cross-validation, error analysis, feature importance
├── 04_price_prediction.ipynb            predict_price() function, demo cases, what-if charts
├── pk_features.py                       small shared helper (feature engineering used by notebooks 03 and 04)
├── data/
│   ├── raw/pakwheels_pakistan_automobile_dataset.csv
│   └── processed/pakwheels_clean.csv, cleaning_log.csv     (written by notebook 01)
├── models/price_model.joblib, metrics.json                 (written by notebook 03)
├── figures/                             all charts as PNG
└── requirements.txt
```

## How to run

```bash
pip install -r requirements.txt
jupyter notebook          # start it from THIS folder: the notebooks use relative paths
```

Run the notebooks **in order, 01 -> 04** (each one reads what the previous one wrote). All four are already executed, so
you can also just open them and read the outputs.

* Notebook 03 takes roughly 6-10 minutes (Random Forest tuning, final fit and cross-validation); the others take seconds.
* `models/price_model.joblib` is ~70 MB. If you push to GitHub, it fits under the 100 MB limit, or add it to `.gitignore`
  and regenerate it by running notebook 03. If you load it with a different scikit-learn version and get an error,
  re-run notebook 03 to regenerate it.
* Google Colab: upload the whole folder (keep the structure), `%cd` into it, then run the notebooks.

## Quick use

```python
# inside notebook 04 (after running its cells)
predict_price("Toyota", "Corolla", 2016, 85_000, 1300, "Karachi", transmission="Manual")
# 2016 Toyota Corolla | 85,000 km | 1300 cc | Karachi
#   Estimated asking price : PKR 3.23 million
#   Likely range (80%)     : PKR 2.81 million  to  PKR 3.74 million
```

## Main results (held-out 20 % test set)

| | Linear Regression | Random Forest |
|---|---|---|
| MAE | PKR 763k | **PKR 428k** |
| RMSE | PKR 3.50M | **PKR 2.41M** |
| R² | 0.72 | **0.87** |
| Median % error | 9.5 % | **5.8 %** |
| Within ±20 % | 79 % | **89 %** |

3-fold cross-validation agrees (MAE 782k vs 436k). Age and engine capacity are the strongest drivers of price.

## Limitations

Asking prices (not final sale prices) from one month in 2024; no information on condition, accident history or exact trim;
`transmission` is only labelled for automatic cars in the source data; rare models and very old / very new cars have less
reliable estimates. See the last sections of notebooks 03 and 04.
