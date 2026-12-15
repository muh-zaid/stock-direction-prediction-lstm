# Data

The dataset is not committed to this repository.

- Source: Kaggle, "Financial Time Series Dataset," https://www.kaggle.com/datasets/programmer3/financial-time-series-dataset/data (accessed March 18, 2026, as cited in the original report)
- File: `financial_timeseries_dataset.csv`
- Expected shape: 3,741 rows x 151 columns (150 lagged-return features for AAPL, GOOGL, MSFT, AMZN, JPM at lags t-0 to t-29, plus a binary `target`)
- Expected class balance: 53.14% of targets equal 1

## How to obtain it

Option 1: download the dataset from its Kaggle page with your own Kaggle account and place `financial_timeseries_dataset.csv` in this `data/` folder.

Option 2: run `python scripts/download_data.py` from the repository root. It uses kagglehub, which requires your own Kaggle authentication, and copies the CSV into `data/`.

Check the dataset page for its license terms before redistributing the file. Features in the source file are pre-normalized (z-scored).
