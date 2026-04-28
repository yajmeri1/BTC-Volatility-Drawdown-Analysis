# BTC-Volatility-Drawdown-Analysis
Quantitative analysis of Bitcoin risk metrics (volatility, drawdown, ATR, liquidation) using Python and financial data
# 📊 Crypto Risk Metrics: Bitcoin Case Study

## Overview

This project analyzes Bitcoin (BTC) price behavior using quantitative risk metrics. It focuses on volatility, drawdowns, and liquidation risk to better understand how Bitcoin behaves as a financial asset.

## Key Features

* 📉 Rolling volatility (7-day and 30-day)
* 📊 Price vs volatility visualization
* 🔻 Maximum drawdown analysis
* 📈 ATR (Average True Range) calculation
* ⚠️ Liquidation risk modeling at multiple leverage levels (2x, 5x, 10x, 20x)
* 📤 Exportable dataset to Excel

## Tools & Libraries

* Python
* pandas
* numpy
* matplotlib
* yfinance

## Data

* Source: Yahoo Finance (BTC-USD)
* Frequency: Hourly data
* Time Range: 2025

## Key Insights

* Bitcoin exhibits high short-term volatility compared to longer rolling windows
* Significant drawdowns highlight the risk of leveraged trading
* Liquidation analysis shows how quickly positions can be wiped out under leverage
* ATR confirms periods of extreme price movement and market instability

## Example Output

* Volatility comparison charts
* Price vs ATR visualization
* Drawdown with liquidation thresholds
* Excel file with all computed metrics

## How to Run

1. Install dependencies:

```
pip install -r requirements.txt
```

2. Run the script:

```
python btc_analysis.py
```

## Future Improvements

* Add Sharpe ratio and risk-adjusted return metrics
* Build an interactive dashboard (Plotly / Streamlit)
* Compare BTC with stocks or other cryptocurrencies
* Backtest trading strategies based on volatility signals

## Author

Yasir Ajmeri
