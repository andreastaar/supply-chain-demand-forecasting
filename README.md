# Supply Chain Demand Forecasting

Predicting product demand across distribution centers using machine learning to reduce stockouts and overstock costs.

## Overview

This project builds a demand forecasting model for supply chain operations. Using historical sales data, seasonal patterns, and external features, the model predicts weekly demand at SKU-location level — enabling smarter inventory decisions.

**Business context:** Inaccurate demand forecasts cause either excess inventory (capital waste) or stockouts (lost revenue). A 10% improvement in forecast accuracy can reduce inventory costs by 20-30%.

## Approach

1. **Exploratory Data Analysis** — trends, seasonality, anomalies
2. **Feature Engineering** — lag features, rolling averages, calendar effects
3. **Modeling** — XGBoost with time-series cross-validation
4. **Evaluation** — MAE, RMSE, MAPE with business interpretation

## Results

| Model | MAE | RMSE | MAPE |
|-------|-----|------|------|
| Baseline (last week) | 142.3 | 198.7 | 18.4% |
| Linear Regression | 98.1 | 134.2 | 12.1% |
| XGBoost | **61.4** | **89.3** | **7.8%** |

XGBoost reduces forecast error by ~57% vs naive baseline.

## Tech Stack

- Python, Pandas, NumPy
- XGBoost, Scikit-learn
- Matplotlib, Seaborn
- Jupyter Notebook

## Project Structure

```
├── data/
│   └── generate_data.py       # Synthetic dataset generator
├── notebooks/
│   └── demand_forecasting.ipynb
├── requirements.txt
└── README.md
```

## Quick Start

```bash
pip install -r requirements.txt
python data/generate_data.py
jupyter notebook notebooks/demand_forecasting.ipynb
```

## Key Insights

- Seasonality accounts for ~35% of demand variance
- Lag-7 and lag-28 features are strongest predictors
- Product category and location drive the remaining variance
