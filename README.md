# Stock Direction Prediction with Classical Models and an LSTM

Group project by Muhammad Zaid Maqsood and Maya Ashelyn Quinanola (CS5352, Machine Learning in Finance).

Can lagged returns predict the direction of stock movement? This project tests that question on 30-day windows of returns for five large-cap stocks (AAPL, GOOGL, MSFT, AMZN, JPM), comparing L1 logistic regression, random forest, XGBoost, and a PyTorch LSTM across ten configurations.

## Data

- Source: Kaggle, "Financial Time Series Dataset," https://www.kaggle.com/datasets/programmer3/financial-time-series-dataset/data (accessed March 18, 2026, as cited in the original report), file `financial_timeseries_dataset.csv`. The CSV is not committed here; see `data/README.md` for acquisition and placement.
- Shape: 3,741 samples, 151 columns: 150 lagged-return features (5 stocks x 30 lags, t-0 to t-29) plus one binary `target`.
- Features are pre-normalized (z-scored) in the source file.
- Class balance: 53.14% up overall.
- Split: chronological 80/20, 2,992 train / 749 test. The same split is used for every model.

## Models

Each model family uses its own hyperparameters, as different families require different settings:

- Logistic regression: L1 penalty, C=0.05, liblinear solver, features standardized with a scaler fit on the training period only.
- Random forest: 200 trees, max depth 5, min samples split 10, min samples leaf 5, balanced class weights, seed 42.
- XGBoost: 200 trees, max depth 4, learning rate 0.05, subsample and column subsample 0.8, seed 42.
- LSTM (PyTorch): input reshaped to (samples, 30 timesteps, 5 stocks), last hidden state to a single sigmoid output, binary cross-entropy, Adam, batch size 50, threshold 0.5. Ten configurations vary hidden size (32/64/128), layers (1/2), dropout (0.1 to 0.5, inactive for single-layer models), learning rate (0.0003 to 0.001), and epochs (50 to 100). The baseline configuration is hidden 64, 1 layer, dropout 0.1, lr 0.001, 100 epochs.

## Results

Test set, n = 749.

| Model | Accuracy | Precision | Recall | F1 |
|---|---:|---:|---:|---:|
| LSTM Baseline | 0.5260 | 0.5516 | 0.5890 | 0.5697 |
| LSTM Exp 2 (best F1 of 10 configs) | 0.5154 | 0.5331 | 0.7268 | 0.6151 |
| Random forest | 0.5020 | 0.5293 | 0.5890 | 0.5575 |
| XGBoost | 0.5007 | 0.5258 | 0.6391 | 0.5769 |
| Logistic regression | 0.4967 | 0.5218 | 0.6591 | 0.5825 |

The remaining LSTM configurations scored between 0.4833 and 0.5127 accuracy in the notebook. The baseline LSTM achieved the highest accuracy of the models compared, and Exp 2 achieved the highest F1.

## Repository structure

```
notebooks/stock_direction_prediction.ipynb   original analysis
data/README.md                               dataset acquisition and placement
scripts/download_data.py                     optional kagglehub download helper
requirements.txt
```

## Running

1. Obtain `financial_timeseries_dataset.csv` as described in `data/README.md` and place it in `data/`.
2. Install dependencies: `pip install -r requirements.txt`
3. Open `notebooks/stock_direction_prediction.ipynb` and run top to bottom.

## Authorship and contributions

This was a group project by Muhammad Zaid Maqsood and Maya Ashelyn Quinanola, as documented in the original report. This repository is prepared and maintained by Muhammad Zaid Maqsood. The original report does not separate individual contributions, so no individual roles are claimed here.
