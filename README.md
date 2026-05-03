# Pairs Trading Engine with Statistical Arbitrage

A production-grade pairs trading engine grounded in statistical arbitrage. Built as a serious quant learning project that spans quantitative finance, applied mathematics, and systems engineering — not a tutorial, but a deployable, defensible system.

---

## Overview

Unlike most beginner quant projects that backtest a single moving average crossover, this engine implements the full quantitative stack used at real hedge funds and prop trading desks:

- Cointegration-based pair selection (Engle-Granger & Johansen tests)
- Kalman-filtered dynamic hedge ratio estimation
- Z-score signal generation
- Kelly-criterion position sizing
- BiLSTM regime prediction model

---

## System Architecture

The engine is organized into six sequential layers plus an ML extension:

| Layer | Description |
|-------|-------------|
| 1 | **Data Pipeline** — Price ingestion and storage |
| 2 | **Pair Selection** — Cointegration testing, not just correlation |
| 3 | **Spread Modeling** — Kalman filter for dynamic hedge ratio |
| 4 | **Signal Generation** — Z-score entry/exit logic |
| 5 | **Risk Management** — Kelly sizing, drawdown limits, regime gating |
| 6 | **Backtesting** — Vectorized backtest with realistic transaction costs |
| ML | **BiLSTM Regime Prediction** — Mean-reverting / trending / breakdown classification |

---

## Tech Stack

**Data & Computation**
- `yfinance` / Polygon.io — price data
- `pandas`, `numpy` — time series manipulation
- `statsmodels` — Engle-Granger, Johansen, ADF cointegration tests
- `pykalman` — Kalman filter implementation

**ML Layer**
- `PyTorch` — BiLSTM regime model
- `scikit-learn` — preprocessing and evaluation

**Infrastructure**
- `Docker` — reproducible research environment
- `PostgreSQL` / Parquet — price data storage
- `Plotly` / `Matplotlib` — equity curve and spread visualization

---

## Key Concepts

**Cointegration vs. Correlation**
Two stocks can have a 0.9 Pearson correlation and still have a spread that drifts to infinity. Cointegration means the spread is stationary — it has a stable mean to revert to. This is validated via the Augmented Dickey-Fuller test on OLS residuals (p-value < 0.05).

**Kalman Filter for Dynamic Hedge Ratio**
OLS gives a static hedge ratio that assumes the relationship between two stocks is fixed forever. The Kalman filter treats the hedge ratio as a hidden state that evolves over time, updating via Bayesian inference at each timestep — catching structural changes weeks before a static model would.

**Kelly Criterion Position Sizing**
Gives the mathematically optimal capital fraction to risk per trade given expected return and variance. Implements full Kelly, half-Kelly, and quarter-Kelly, all configurable.

**BiLSTM Regime Prediction**
A bidirectional LSTM takes a rolling window of spread residuals and predicts one of three regimes:
- `mean-reverting` — trade normally
- `trending` — reduce size
- `breakdown` — exit all positions

If the model assigns >30% probability to a breakdown regime, the trade signal is skipped.


---

## Required Reading

- [*Advances in Financial Machine Learning* — Marcos Lopez de Prado](https://a.co/d/0ijEvwRr)