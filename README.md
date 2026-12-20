# Stock Market Data Analysis and Visualization

Data Visualization using Python (DVP) academic project for exploring five Indian equities: TCS, INFY, RELIANCE, HDFCBANK and ITC.

**[Open the interactive web dashboard](https://varshith18-01.github.io/Stock-Market-Data-Analysis/)** · [Original PBL report](PBL_Report.pdf)

## Run locally

```sh
pip install -r requirements.txt
python generate_data.py
python stock_market_analyzer.py
```

Use `python stock_market_analyzer.py --no-show` to generate charts without opening the desktop window. To run the browser dashboard locally, use `python -m http.server 8000` and open http://localhost:8000.

## Project files

- `generate_data.py`: deterministic synthetic daily OHLCV data generator
- `stock_data.csv`: 3,800 observations across five symbols from Jan 2023 to Nov 2025
- `stock_market_analyzer.py`: data cleaning, trend, returns, annualised volatility, risk/return, monthly volume, RSI, Bollinger Bands and correlation; saves charts in `output/` and opens a Matplotlib dashboard
- `index.html`: responsive interactive dashboard with stock and range selectors, charts, correlation matrix, comparison and CSV download
- `PBL_Report.pdf`: supplied project report, retained unchanged
- `requirements.txt`: Python dependencies

## Outcome mapping

- PO1, PO2, PO3, PO4, PO5, PO9, PO10, PO11
- PSO1, PSO2, PSO3
- SDG4, SDG8, SDG9, SDG10

## Data note

This project uses **simulated**, not actual or live exchange prices. The implementation and sample dataset are reconstructed from the supplied report; numerical results may differ from the original screenshots. For education only, not investment advice.
