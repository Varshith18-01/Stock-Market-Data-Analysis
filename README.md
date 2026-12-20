# Stock Market Data Analysis and Visualization

A Data Visualization using Python (DVP) project for educational exploration of five Indian equities: TCS, INFY, RELIANCE, HDFCBANK and ITC. The included dataset is synthetic, deterministic and is not live exchange data or investment advice.

## Run the Python analysis

```sh
pip install -r requirements.txt
python generate_data.py
python stock_market_analyzer.py
```

The analysis cleans daily OHLCV data, calculates daily returns, SMA20/SMA50, annualised volatility, risk/return, monthly volume, RSI14, Bollinger Bands and return correlations. It saves charts to `output/` and opens an interactive Matplotlib dashboard.

## Web prototype

Open `index.html` or use GitHub Pages to select a stock, date range, moving averages, inspect risk and return, and download the simulated dataset.

## Outcome mapping

PO1, PO2, PO3, PO4, PO5, PO9, PO10, PO11; PSO1, PSO2, PSO3; SDG4, SDG8, SDG9, SDG10.

The sample dataset and source are reconstructed from the supplied PBL report for demonstration; sampled figures may differ from the report's original screenshots.
