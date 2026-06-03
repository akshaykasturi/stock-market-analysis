# Indian Stock Market Analysis (2020-2025)

A data analytics project analysing 26 NSE listed stocks across 7 sectors
using Python, Pandas, SQL and data visualisation libraries.

## Project Structure
stock-market-project/
│
├── data/
│   ├── raw/          # raw downloaded CSVs
│   ├── cleaned/      # cleaned CSVs
│   └── stocks.db     # SQLite database
│
├── notebooks/
│   ├── data_collection.ipynb
│   └── data_cleaning.ipynb
│
├── requirements.txt
└── README.md

## Key Findings
- SUNPHARMA was the best performing stock (357% return, low risk)
- Pharma sector outperformed all others over 5 years
- 20/26 stocks beat the NIFTY index
- Banking sector had worst risk-adjusted returns

## Tools & Libraries
- Python 3.11
- Pandas, NumPy
- Matplotlib, Seaborn, Plotly
- SQLite3
- yfinance

## How to Run
1. Clone the repo
2. Install dependencies: `pip install -r requirements.txt`
3. Run notebooks in order: data_collection → data_cleaning